"""Scoring engine for diagnostic instruments.

Research prototype - not a medical device, no clinical validation.

Fail-closed contract (inventory follow-ups WS-N042, implemented 2026-11-22):

* ``result["scorable"]`` is True only if the instrument's scoring method is
  implemented AND the responses are complete and valid.
* Otherwise ``severity``/``status`` is one of ``incomplete``, ``invalid`` or
  ``not_implemented``; no clinical label or action is derived and ``total_score``
  must not be interpreted (it is kept at 0 only for template compatibility;
  ``details["score_not_valid"]`` is set).
* Missing answers are never treated as 0 (DIAG-SCORE-COMP-001).
* Instruments whose method has no implementation (DIAG-DISPATCH-001) are
  reported as ``not_implemented`` instead of an empty "unknown" result.
* Critical-item alerts still fire for items that WERE answered positively, even
  if the rest of the questionnaire is incomplete (safety first).
"""
from typing import Any

_GREY = "#9E9E9E"

_STATUS_LABELS = {
    "incomplete": {"de": "Unvollständig - nicht auswertbar",
                   "en": "Incomplete - cannot be scored"},
    "invalid": {"de": "Ungültige Antworten - nicht auswertbar",
                "en": "Invalid responses - cannot be scored"},
    "not_implemented": {"de": "Auswertung für dieses Instrument nicht implementiert",
                        "en": "Scoring for this instrument is not implemented"},
}


# ---------------------------------------------------------------------------
# Input handling
# ---------------------------------------------------------------------------

def _to_int(value):
    """Return an int for ints / integer-valued numerics / digit strings, else None.

    Booleans, None, empty strings, fractional floats and arbitrary text are rejected.
    """
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return int(value) if value.is_integer() else None
    if isinstance(value, str):
        s = value.strip()
        if s.lstrip("+-").isdigit():
            return int(s)
    return None


def _option_values(options) -> set:
    """Collect the integer 'value' fields of a response_options list."""
    vals = set()
    if isinstance(options, list):
        for opt in options:
            if isinstance(opt, dict):
                v = _to_int(opt.get("value"))
                if v is not None:
                    vals.add(v)
    return vals


def _allowed_values(test_def, item) -> set:
    return _option_values(item.get("response_options") or test_def.get("response_options"))


def _is_blank(value) -> bool:
    return value is None or (isinstance(value, str) and value.strip() == "")


def _check_responses(test_def, method, responses):
    """Return (missing_keys, invalid_keys). Nothing is defaulted to 0."""
    items = test_def.get("items", [])
    missing, invalid = [], []

    def check(key, allowed):
        if key not in responses or _is_blank(responses[key]):
            missing.append(key)
            return
        v = _to_int(responses[key])
        if v is None or (allowed and v not in allowed):
            invalid.append(key)

    if method == "endorsement_count_plus_distress":
        rf = test_def.get("response_format", {})
        e_allowed = _option_values(rf.get("endorsement", {}).get("options"))
        d_allowed = _option_values(rf.get("distress", {}).get("options"))
        for it in items:
            k = str(it["number"])
            check(f"{k}_endorsed", e_allowed)
            dk = f"{k}_distress"
            if dk in responses and not _is_blank(responses[dk]):
                v = _to_int(responses[dk])
                if v is None or (d_allowed and v not in d_allowed):
                    invalid.append(dk)
    elif method == "classification":
        # C-SSRS has branching: not every item is answered. Require at least one answer.
        answered = [str(it["number"]) for it in items if str(it["number"]) in responses]
        if not answered:
            missing.extend(str(it["number"]) for it in items)
        for k in answered:
            check(k, None)
    else:
        for it in items:
            if it.get("response_type") == "days":
                continue  # impact-day items never enter the item score
            check(str(it["number"]), _allowed_values(test_def, it))
        imp = test_def.get("impairment_item")
        if imp:
            check(str(imp["number"]), _option_values(imp.get("response_options")))

    # Optional impact-day items (WHODAS H1-H3): validated only if present.
    for imp_item in test_def.get("impact_items", []):
        code = imp_item.get("code")
        if code in responses and not _is_blank(responses[code]):
            lo, hi = (imp_item.get("range") or [0, 30])[:2]
            v = _to_int(responses[code])
            if v is None or not (lo <= v <= hi):
                invalid.append(code)

    return missing, invalid


def _unscorable(result, status, test_def, missing=None, invalid=None, note=None):
    result["scorable"] = False
    result["status"] = status
    result["severity"] = status
    result["label"] = dict(_STATUS_LABELS[status])
    result["color"] = _GREY
    result["action"] = None
    result["details"]["score_not_valid"] = True
    if missing:
        result["details"]["missing_items"] = list(missing)
    if invalid:
        result["details"]["invalid_items"] = list(invalid)
    if note:
        result["details"]["note"] = note
    scoring = test_def.get("scoring", {})
    if scoring.get("method") == "classification":
        # Never withhold crisis resources.
        result["details"]["emergency_resources"] = scoring.get("emergency_resources", {})
    return result


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def score_test(test_def: dict, responses: dict[str, int]) -> dict[str, Any]:
    """Score a completed test based on its definition and user responses.

    Args:
        test_def: The test definition JSON (loaded from tests/*.json)
        responses: Dict mapping item number (str) to selected value (int)

    Returns:
        Dict with total_score, severity, label, color, subscales, alerts,
        plus ``scorable``/``status`` (see module docstring).
    """
    scoring = test_def.get("scoring", {})
    method = scoring.get("method", "sum")
    items = test_def.get("items", [])
    result = {
        "test_id": test_def["id"],
        "test_name": test_def["name"],
        "method": method,
        "total_score": 0,
        "max_score": 0,
        "severity": "unknown",
        "label": {"de": "Nicht berechenbar", "en": "Cannot compute"},
        "color": _GREY,
        "subscales": [],
        "alerts": [],
        "action": None,
        "details": {},
        "scorable": True,
        "status": "scored",
    }

    if not isinstance(responses, dict):
        return _unscorable(result, "invalid", test_def, note="responses must be an object")

    scorer = _SCORERS.get(method)
    if method == "algorithm":
        scorer = _algorithm_scorer(test_def, scoring)

    if scorer is None:
        _unscorable(result, "not_implemented", test_def,
                    note=f"scoring method '{method}' has no implementation")
    else:
        missing, invalid = _check_responses(test_def, method, responses)
        if invalid:
            _unscorable(result, "invalid", test_def, missing=missing, invalid=invalid)
        elif missing:
            _unscorable(result, "incomplete", test_def, missing=missing)
        else:
            result = scorer(test_def, scoring, items, responses, result)

    # Check critical items (also for unscorable results: answered critical items must alert)
    _check_critical_items(test_def, responses, result)

    return result


def _score_sum(test_def, scoring, items, responses, result):
    """Simple sum scoring (PHQ-9, GAD-7, PCL-5, OCI-R, SSS-8, ISI, SCOFF)."""
    total = 0
    for item in items:
        key = str(item["number"])
        if key in responses:
            total += int(responses[key])

    score_range = scoring.get("range", [0, 100])
    result["total_score"] = total
    result["max_score"] = score_range[1]

    # Find severity threshold
    for thresh in scoring.get("thresholds", []):
        if thresh["min"] <= total <= thresh["max"]:
            result["severity"] = thresh.get("severity", "unknown")
            result["label"] = thresh.get("label", {})
            result["color"] = thresh.get("color", "#9E9E9E")
            break

    # Score subscales
    for sub in scoring.get("subscales", []):
        sub_total = sum(int(responses.get(str(i), 0)) for i in sub["items"])
        sub_range = sub.get("range", [0, 0])
        result["subscales"].append({
            "name": sub["name"],
            "score": sub_total,
            "max_score": sub_range[1] if sub_range else 0
        })

    # Action guide
    action_guide = scoring.get("action_guide", {})
    if action_guide:
        for lang in ["de", "en"]:
            if lang in action_guide:
                for ag in action_guide[lang]:
                    parts = ag["range"].split("-")
                    low, high = int(parts[0]), int(parts[1])
                    if low <= total <= high:
                        if "action" not in result or result["action"] is None:
                            result["action"] = {}
                        result["action"][lang] = ag["action"]

    return result


def _score_mean(test_def, scoring, items, responses, result):
    """Mean scoring (DES-II)."""
    values = []
    for item in items:
        key = str(item["number"])
        if key in responses:
            values.append(int(responses[key]))

    if values:
        mean_val = sum(values) / len(values)
    else:
        mean_val = 0

    result["total_score"] = round(mean_val, 1)
    result["max_score"] = scoring.get("range", [0, 100])[1]

    for thresh in scoring.get("thresholds", []):
        if thresh["min"] <= mean_val <= thresh["max"]:
            result["severity"] = thresh.get("severity", "unknown")
            result["label"] = thresh.get("label", {})
            result["color"] = thresh.get("color", "#9E9E9E")
            break

    # Subscales
    for sub in scoring.get("subscales", []):
        sub_values = [int(responses.get(str(i), 0)) for i in sub["items"]]
        sub_mean = sum(sub_values) / len(sub_values) if sub_values else 0
        result["subscales"].append({
            "name": sub["name"],
            "score": round(sub_mean, 1),
            "max_score": 100
        })

    return result


def _score_threshold_count(test_def, scoring, items, responses, result):
    """Count items exceeding their individual thresholds (ASRS)."""
    count = 0
    for item in items:
        key = str(item["number"])
        threshold = item.get("scoring_threshold", 2)
        if key in responses and int(responses[key]) >= threshold:
            count += 1

    result["total_score"] = count
    result["max_score"] = len(items)

    for thresh in scoring.get("thresholds", []):
        if thresh["min"] <= count <= thresh["max"]:
            result["severity"] = thresh.get("severity", "unknown")
            result["label"] = thresh.get("label", {})
            result["color"] = thresh.get("color", "#9E9E9E")
            break

    return result


def _score_directional_sum(test_def, scoring, items, responses, result):
    """Directional scoring (AQ-10): score based on agree/disagree direction."""
    total = 0
    for item in items:
        key = str(item["number"])
        direction = item.get("scoring_direction", "agree")
        if key in responses:
            val = int(responses[key])
            if direction == "agree" and val <= 1:  # 0=definitely agree, 1=slightly agree
                total += 1
            elif direction == "disagree" and val >= 2:  # 2=slightly disagree, 3=definitely disagree
                total += 1

    result["total_score"] = total
    result["max_score"] = len(items)

    for thresh in scoring.get("thresholds", []):
        if thresh["min"] <= total <= thresh["max"]:
            result["severity"] = thresh.get("severity", "unknown")
            result["label"] = thresh.get("label", {})
            result["color"] = thresh.get("color", "#9E9E9E")
            break

    return result


def _algorithm_scorer(test_def, scoring):
    """Pick the scorer for method 'algorithm' from the definition itself.

    Only definitions that really carry the rule are scored; anything else is
    reported as not implemented (no vacuous success, DIAG-MDQ-001).
    """
    if scoring.get("diagnostic_algorithm", {}).get("ptsd", {}).get("criteria"):
        return _score_algorithm  # ITQ (ICD-11 PTSD / CPTSD)
    if test_def.get("id") == "mdq":
        return _score_mdq
    return None


def _score_algorithm(test_def, scoring, items, responses, result):
    """Algorithm-based scoring (ITQ) with diagnostic criteria.

    Endorsement threshold is ">= criterion['threshold']" (ITQ: score >= 2), see
    Cloitre et al. 2018, DOI 10.1111/acps.12956.
    """
    diag_algo = scoring.get("diagnostic_algorithm", {})

    # Score subscales first
    for sub in scoring.get("subscales", []):
        sub_total = sum(int(responses.get(str(i), 0)) for i in sub["items"])
        result["subscales"].append({
            "name": sub["name"],
            "score": sub_total,
            "max_score": sub.get("range", [0, 8])[1]
        })

    # Check PTSD criteria
    ptsd_met = True
    ptsd_criteria = diag_algo.get("ptsd", {}).get("criteria", [])
    for criterion in ptsd_criteria:
        endorsed = sum(
            1 for i in criterion["items"]
            if int(responses.get(str(i), 0)) >= criterion["threshold"]
        )
        if endorsed < criterion["min_endorsed"]:
            ptsd_met = False
            break

    # Check CPTSD criteria (requires PTSD + DSO)
    cptsd_met = False
    if ptsd_met:
        cptsd_met = True
        additional = diag_algo.get("cptsd", {}).get("additional_criteria", [])
        for criterion in additional:
            endorsed = sum(
                1 for i in criterion["items"]
                if int(responses.get(str(i), 0)) >= criterion["threshold"]
            )
            if endorsed < criterion["min_endorsed"]:
                cptsd_met = False
                break

    if cptsd_met:
        result["severity"] = "cptsd"
        result["label"] = {"de": "Kriterien für Komplexe PTBS erfüllt", "en": "Complex PTSD criteria met"}
        result["color"] = "#B71C1C"
    elif ptsd_met:
        result["severity"] = "ptsd"
        result["label"] = {"de": "Kriterien für PTBS erfüllt", "en": "PTSD criteria met"}
        result["color"] = "#F44336"
    else:
        result["severity"] = "below_threshold"
        result["label"] = {"de": "Kriterien nicht erfüllt", "en": "Criteria not met"}
        result["color"] = "#4CAF50"

    result["details"]["ptsd_criteria_met"] = ptsd_met
    result["details"]["cptsd_criteria_met"] = cptsd_met

    return result


def _score_mdq(test_def, scoring, items, responses, result):
    """Mood Disorder Questionnaire (Hirschfeld et al. 2000), screening rule.

    Positive screen only if ALL three criteria hold: (1) >= 7 'yes' in the 13
    symptom items (section q1), (2) 'yes' on the clustering item (section q2),
    (3) impairment item rated moderate (2) or serious (3). Screening aid only,
    no diagnosis (DIAG-MDQ-001). Rule as stated in tests/mdq.json scoring_rule.
    """
    symptom_keys = [str(i["number"]) for i in items if i.get("section") == "q1"]
    cluster_keys = [str(i["number"]) for i in items if i.get("section") == "q2"]
    imp = test_def.get("impairment_item") or {}
    if len(symptom_keys) != 13 or len(cluster_keys) != 1 or "number" not in imp:
        return _unscorable(result, "not_implemented", test_def,
                           note="MDQ definition lacks the 13/1/impairment structure")

    yes_count = sum(1 for k in symptom_keys if _to_int(responses[k]) == 1)
    crit_symptoms = yes_count >= 7
    crit_cluster = _to_int(responses[cluster_keys[0]]) == 1
    crit_impairment = _to_int(responses[str(imp["number"])]) >= 2
    positive = crit_symptoms and crit_cluster and crit_impairment

    result["total_score"] = yes_count
    result["max_score"] = 13
    thresholds = scoring.get("thresholds", [])
    pick = thresholds[1] if positive and len(thresholds) > 1 else (thresholds[0] if thresholds else {})
    result["severity"] = "positive_screen" if positive else "negative_screen"
    result["label"] = pick.get("label", {})
    result["color"] = pick.get("color", _GREY)
    result["details"]["criteria"] = {
        "symptoms_ge_7_of_13": crit_symptoms,
        "clustering_yes": crit_cluster,
        "impairment_moderate_or_serious": crit_impairment,
    }
    result["details"]["symptom_yes_count"] = yes_count
    return result


def _score_classification(test_def, scoring, items, responses, result):
    """Classification-based scoring (C-SSRS).

    Local simplification: six booleans mapped to the highest positive class. This
    is NOT the original branching C-SSRS and no validated crisis assessment.
    """
    risk_levels = scoring.get("risk_levels", [])
    highest_level = risk_levels[0] if risk_levels else None

    for item in items:
        key = str(item["number"])
        if key in responses and int(responses[key]) > 0:
            # Find the corresponding risk level
            for level in risk_levels:
                if item["number"] in level.get("items_positive", []):
                    highest_level = level

    if highest_level:
        result["severity"] = highest_level.get("level", "unknown")
        result["label"] = highest_level.get("label", {})
        result["color"] = highest_level.get("color", "#9E9E9E")
        result["action"] = highest_level.get("action", {})

    # Always include emergency resources for C-SSRS
    result["details"]["emergency_resources"] = scoring.get("emergency_resources", {})

    return result


def _score_endorsement(test_def, scoring, items, responses, result):
    """Endorsement count + distress (PQ-16)."""
    endorsed = 0
    distress_total = 0

    for item in items:
        key = str(item["number"])
        endorse_key = f"{key}_endorsed"
        distress_key = f"{key}_distress"

        if endorse_key in responses and int(responses[endorse_key]) > 0:
            endorsed += 1
            if distress_key in responses:
                distress_total += int(responses[distress_key])

    result["total_score"] = endorsed
    result["max_score"] = len(items)
    result["details"]["distress_score"] = distress_total
    result["details"]["distress_max"] = len(items) * 3

    for thresh in scoring.get("thresholds", []):
        if thresh["min"] <= endorsed <= thresh["max"]:
            result["severity"] = thresh.get("severity", "unknown")
            result["label"] = thresh.get("label", {})
            result["color"] = thresh.get("color", "#9E9E9E")
            break

    return result


def _score_domain_mean(test_def, scoring, items, responses, result):
    """Domain-based scoring (PID-5-BF).

    Domain sums over complete answers only (completeness is enforced before this
    function runs; no zero-filling). The 'hitop' tag is a heuristic mapping, not
    a validated HiTOP score.
    """
    domains = scoring.get("domains", [])
    domain_thresholds = scoring.get("thresholds_per_domain", [])

    for domain in domains:
        domain_sum = sum(int(responses.get(str(i), 0)) for i in domain["items"])
        domain_range = domain.get("range", [0, 15])

        domain_severity = "low"
        domain_label = {}
        domain_color = "#4CAF50"
        for thresh in domain_thresholds:
            if thresh["min"] <= domain_sum <= thresh["max"]:
                domain_severity = thresh["severity"]
                domain_label = thresh["label"]
                domain_color = thresh["color"]
                break

        result["subscales"].append({
            "name": domain["name"],
            "score": domain_sum,
            "max_score": domain_range[1],
            "severity": domain_severity,
            "label": domain_label,
            "color": domain_color,
            "hitop": domain.get("hitop", ""),
            "icd11_trait": domain.get("icd11_trait", "")
        })

    # Overall score = sum of all domains
    total = sum(int(responses.get(str(i), 0)) for i in range(1, len(items) + 1))
    result["total_score"] = total
    result["max_score"] = len(items) * 3
    result["details"]["hitop_note"] = {
        "de": "HiTOP-Zuordnung ist eine heuristische Kennzeichnung, kein validierter HiTOP-Score.",
        "en": "HiTOP tags are a heuristic labelling, not a validated HiTOP score.",
    }

    return result


def _score_simple_sum(test_def, scoring, items, responses, result):
    """Simple sum scoring (WHODAS 2.0, 12 items).

    Only the simple 0-48 sum is implemented. The complex (IRT) scoring named in
    the method string is NOT implemented (DIAG-WHODAS-001); no percentage
    normalisation is presented as IRT. The impact-day items H1-H3
    (``impact_items``) stay outside the 12-item score and are only reported.
    """
    likert_items = [i for i in items if i.get("response_type") != "days"]
    total = sum(int(responses.get(str(i["number"]), 0)) for i in likert_items)

    simple_range = scoring.get("simple", {}).get("range", [0, 48])
    result["total_score"] = total
    result["max_score"] = simple_range[1]

    for thresh in scoring.get("thresholds_simple", []):
        if thresh["min"] <= total <= thresh["max"]:
            result["severity"] = thresh.get("severity", "unknown")
            result["label"] = thresh.get("label", {})
            result["color"] = thresh.get("color", "#9E9E9E")
            break

    # Domain scores
    for domain in scoring.get("domains", []):
        dom_total = sum(int(responses.get(str(i), 0)) for i in domain["items"] if not any(
            it.get("response_type") == "days" for it in items if it["number"] == i
        ))
        result["subscales"].append({
            "name": domain["name"],
            "score": dom_total,
            "max_score": len(domain["items"]) * 4
        })

    # Legacy: days items inside items
    for item in items:
        if item.get("response_type") == "days":
            key = str(item["number"])
            if key in responses:
                result["details"][f"item_{key}_days"] = int(responses.get(key, 0))

    # Impact-day items H1-H3 (reported separately, never summed)
    impact = {}
    for imp_item in test_def.get("impact_items", []):
        code = imp_item.get("code")
        if code in responses and not _is_blank(responses[code]):
            impact[code] = int(responses[code])
    if impact:
        result["details"]["impact_days"] = impact

    result["details"]["scoring_applied"] = "simple_sum"
    result["details"]["irt_scoring"] = "not_implemented"
    return result


_SCORERS = {
    "sum": _score_sum,
    "mean": _score_mean,
    "threshold_count": _score_threshold_count,
    "directional_sum": _score_directional_sum,
    "classification": _score_classification,
    "endorsement_count_plus_distress": _score_endorsement,
    "domain_mean": _score_domain_mean,
    "simple_sum_and_complex": _score_simple_sum,
}
# 'algorithm' is resolved per definition by _algorithm_scorer(). All other method
# names found in tests/*.json (crafft_algorithm, subscale_sum, sum_with_reverse,
# domain_threshold_triage, subscale_sum_to_t, subscale_sum_and_total,
# subscale_sum_with_reverse) are intentionally absent: they are reported as
# 'not_implemented' until a source-verified implementation exists.


def _check_critical_items(test_def, responses, result):
    """Check for critical items that trigger alerts."""
    scoring = test_def.get("scoring", {})

    # PHQ-9 Item 9 (suicidality)
    critical = scoring.get("critical_item")
    if critical:
        key = str(critical["item_number"])
        val = _to_int(responses.get(key))
        if val is not None and val > 0:
            result["alerts"].append(critical["alert"])

    # General critical items
    for item in test_def.get("items", []):
        if item.get("critical"):
            key = str(item["number"])
            val = _to_int(responses.get(key))
            if val is not None and val > 0:
                result["alerts"].append({
                    "de": f"WARNUNG: Kritisches Item {item['number']} positiv beantwortet!",
                    "en": f"WARNING: Critical item {item['number']} endorsed!"
                })


def get_score_percentage(result: dict) -> float:
    """Get score as percentage 0-100 (0.0 for results that are not scorable)."""
    if not result.get("scorable", True) or result["max_score"] == 0:
        return 0.0
    return round((result["total_score"] / result["max_score"]) * 100, 1)
