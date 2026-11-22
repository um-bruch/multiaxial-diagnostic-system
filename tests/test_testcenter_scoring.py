"""Fail-closed scoring contract of the Testcenter (inventory WS-N042 follow-ups, 2026-11-22).

Pure-Python tests, no Flask, no database, no patient data. Expected values come from
the instruments' original rules (MDQ: Hirschfeld et al. 2000; ITQ: Cloitre et al. 2018,
endorsement >= 2; WHODAS 2.0: simple sum of 12 items 0-48), not from the code under test.

Covers: DIAG-SCORE-COMP-001 (missingness), DIAG-DISPATCH-001 (unimplemented methods),
DIAG-MDQ-001 (routing + rule), DIAG-ITQ-DOC-001 (>= 2), DIAG-WHODAS-001 (impact items, IRT).
Research prototype - no clinical validation is claimed.
"""
import json
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TC = os.path.join(ROOT, "_data", "testcenter")
sys.path.insert(0, TC)

import scoring  # noqa: E402

NOT_IMPLEMENTED_IDS = ["crafft", "cries8", "dast10", "dsm5_xc_parent",
                       "rcads_25", "scared_c", "sdq_self", "snap_iv_26"]


def load(test_id):
    with open(os.path.join(TC, "tests", f"{test_id}.json"), encoding="utf-8") as fh:
        return json.load(fh)


def all_ids():
    return sorted(f[:-5] for f in os.listdir(os.path.join(TC, "tests")) if f.endswith(".json"))


def full_valid(tdef, value=None):
    """A complete, valid answer set. value=None -> first option of each item."""
    resp = {}
    method = tdef["scoring"]["method"]
    for it in tdef["items"]:
        k = str(it["number"])
        if it.get("response_type") == "days":
            continue
        if method == "endorsement_count_plus_distress":
            resp[f"{k}_endorsed"] = 0
            continue
        opts = it.get("response_options") or tdef.get("response_options") or []
        vals = [o["value"] for o in opts]
        resp[k] = (value if value in vals else vals[0]) if vals else 0
    imp = tdef.get("impairment_item")
    if imp:
        resp[str(imp["number"])] = imp["response_options"][0]["value"]
    return resp


# --- DIAG-SCORE-COMP-001 -------------------------------------------------------

def test_empty_phq9_is_incomplete_not_none():
    r = scoring.score_test(load("phq9"), {})
    assert r["scorable"] is False
    assert r["status"] == r["severity"] == "incomplete"
    assert r["action"] is None
    assert set(r["details"]["missing_items"]) == {str(i) for i in range(1, 10)}


def test_complete_zero_phq9_is_scorable_minimal():
    r = scoring.score_test(load("phq9"), {str(i): 0 for i in range(1, 10)})
    assert r["scorable"] is True and r["status"] == "scored"
    assert r["total_score"] == 0  # PHQ-9 0-4 = minimal (original rule)
    assert r["alerts"] == []


def test_partial_phq9_incomplete_but_critical_item_still_alerts():
    r = scoring.score_test(load("phq9"), {"9": 1})
    assert r["scorable"] is False and r["severity"] == "incomplete"
    assert r["alerts"], "an answered positive suicidality item must still raise an alert"


def test_invalid_values_rejected():
    t = load("phq9")
    base = {str(i): 0 for i in range(1, 10)}
    for bad in (7, -1, "abc", True, None, 1.5, [1]):
        r = scoring.score_test(t, {**base, "3": bad})
        assert r["scorable"] is False, bad
        assert r["severity"] in ("invalid", "incomplete"), bad
    r = scoring.score_test(t, {**base, "3": "2"})  # digit string is accepted
    assert r["scorable"] is True and r["total_score"] == 2


def test_responses_must_be_object():
    r = scoring.score_test(load("phq9"), [1, 2, 3])
    assert r["scorable"] is False and r["severity"] == "invalid"


def test_pid5bf_partial_is_not_zero_filled():
    t = load("pid5bf")
    resp = {str(i): 1 for i in range(1, 26)}
    del resp["7"]
    r = scoring.score_test(t, resp)
    assert r["scorable"] is False and r["details"]["missing_items"] == ["7"]


def test_cssrs_empty_incomplete_keeps_emergency_resources():
    r = scoring.score_test(load("cssrs"), {})
    assert r["scorable"] is False and r["severity"] == "incomplete"
    assert r["details"].get("emergency_resources")


@pytest.mark.parametrize("test_id", [i for i in all_ids() if i not in NOT_IMPLEMENTED_IDS])
def test_every_implemented_instrument_scores_when_complete_and_never_when_empty(test_id):
    t = load(test_id)
    ok = scoring.score_test(t, full_valid(t))
    assert ok["scorable"] is True, (test_id, ok["details"])
    empty = scoring.score_test(t, {})
    assert empty["scorable"] is False
    assert empty["severity"] == "incomplete"


# --- DIAG-DISPATCH-001 -----------------------------------------------------------

@pytest.mark.parametrize("test_id", NOT_IMPLEMENTED_IDS)
def test_unimplemented_methods_are_explicitly_not_scorable(test_id):
    t = load(test_id)
    r = scoring.score_test(t, full_valid(t))
    assert r["scorable"] is False
    assert r["status"] == r["severity"] == "not_implemented"
    assert r["action"] is None
    assert scoring.get_score_percentage(r) == 0.0


def test_unknown_method_fails_closed():
    t = {"id": "x", "name": {"de": "x"}, "scoring": {"method": "no_such_method"}, "items": []}
    r = scoring.score_test(t, {})
    assert r["scorable"] is False and r["severity"] == "not_implemented"


def test_algorithm_without_rule_is_not_vacuously_positive():
    t = {"id": "other", "name": {"de": "x"}, "scoring": {"method": "algorithm"},
         "items": [{"number": 1}], "response_options": [{"value": 0}, {"value": 1}]}
    r = scoring.score_test(t, {"1": 0})
    assert r["scorable"] is False and r["severity"] == "not_implemented"


# --- DIAG-MDQ-001 ----------------------------------------------------------------

def mdq(yes=0, cluster=0, impairment=0):
    resp = {str(i): (1 if i <= yes else 0) for i in range(1, 14)}
    resp["14"] = cluster
    resp["15"] = impairment
    return scoring.score_test(load("mdq"), resp)


def test_mdq_all_zero_is_negative_and_never_ptsd_flags():
    r = mdq()
    assert r["scorable"] is True and r["severity"] == "negative_screen"
    assert r["severity"] not in ("cptsd", "ptsd")
    assert "ptsd_criteria_met" not in r["details"]
    assert r["details"]["criteria"] == {"symptoms_ge_7_of_13": False,
                                        "clustering_yes": False,
                                        "impairment_moderate_or_serious": False}


@pytest.mark.parametrize("yes,cluster,imp,positive", [
    (7, 1, 2, True),    # boundary: exactly 7, moderate
    (13, 1, 3, True),
    (6, 1, 3, False),   # one symptom short
    (7, 0, 3, False),   # no clustering
    (7, 1, 1, False),   # only minor problem
    (7, 1, 0, False),
])
def test_mdq_rule(yes, cluster, imp, positive):
    r = mdq(yes, cluster, imp)
    assert (r["severity"] == "positive_screen") is positive
    assert r["total_score"] == yes


def test_mdq_impairment_item_is_required():
    resp = {str(i): 0 for i in range(1, 15)}
    r = scoring.score_test(load("mdq"), resp)
    assert r["scorable"] is False and r["details"]["missing_items"] == ["15"]


# --- DIAG-ITQ-DOC-001 ------------------------------------------------------------

def itq(overrides, base=0):
    resp = {str(i): base for i in range(1, 19)}
    resp.update({str(k): v for k, v in overrides.items()})
    return scoring.score_test(load("itq"), resp)


def test_itq_threshold_is_greater_or_equal_two():
    assert itq({}, base=1)["severity"] == "below_threshold"   # 1 < 2
    assert itq({}, base=2)["severity"] == "cptsd"             # 2 counts (>= 2)
    assert itq({}, base=3)["severity"] == "cptsd"
    ptsd_only = itq({1: 2, 3: 2, 5: 2, 7: 2})                 # PTSD clusters, no DSO
    assert ptsd_only["severity"] == "ptsd"


def test_itq_prose_states_ge_2_not_gt_2():
    de = load("itq")["scoring"]["description"]
    for lang in ("de", "en"):
        assert "≥2" in de[lang] and ">2" not in de[lang].replace("≥2", "")
    assert "_correction_note" in load("itq")["scoring"]


# --- DIAG-WHODAS-001 -------------------------------------------------------------

def test_whodas_impact_items_stay_outside_score_and_irt_is_flagged():
    t = load("whodas12")
    base = {str(i): 4 for i in range(1, 13)}
    r = scoring.score_test(t, {**base, "H1": 30, "H2": 5, "H3": 0})
    assert r["total_score"] == 48 and r["max_score"] == 48     # simple sum only
    assert r["details"]["impact_days"] == {"H1": 30, "H2": 5, "H3": 0}
    assert r["details"]["irt_scoring"] == "not_implemented"
    assert r["details"]["scoring_applied"] == "simple_sum"
    assert scoring.score_test(t, base)["total_score"] == 48     # impact items optional


def test_whodas_missing_item_or_bad_days():
    t = load("whodas12")
    base = {str(i): 2 for i in range(1, 13)}
    del base["5"]
    assert scoring.score_test(t, base)["severity"] == "incomplete"
    ok = {str(i): 2 for i in range(1, 13)}
    assert scoring.score_test(t, {**ok, "H1": 31})["severity"] == "invalid"
    assert scoring.score_test(t, {**ok, "H1": -1})["severity"] == "invalid"
