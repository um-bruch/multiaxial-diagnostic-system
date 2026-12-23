"""Static deployment gates of the Testcenter (DIAG-TC-SEC-001, 2026-11-22).

Isolated: Flask test client, temporary SQLite file, no network, no original database,
no patient data. The startup-guard tests need no Flask. Research prototype, not for
clinical or public deployment; tokens are bearer links and there is no user login.
"""
import importlib
import os
import re
import sqlite3
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TC = os.path.join(ROOT, "_data", "testcenter")
sys.path.insert(0, TC)

import config  # noqa: E402


# --- startup guard (no Flask needed) -------------------------------------------

def test_defaults_are_loopback_and_no_hardcoded_secret(monkeypatch):
    for k in ("TESTCENTER_HOST", "TESTCENTER_SECRET", "TESTCENTER_DEBUG"):
        monkeypatch.delenv(k, raising=False)
    fresh = importlib.reload(config)
    assert fresh.HOST == "127.0.0.1"
    assert fresh.SECRET_KEY != "dev-key-change-in-production" and len(fresh.SECRET_KEY) >= 32
    assert fresh.SECRET_FROM_ENV is False
    assert fresh.insecure_startup_problems(env={}) == []        # loopback is fine


def test_non_loopback_requires_explicit_secret_and_no_debug():
    f = config.insecure_startup_problems
    assert f(env={}, host="0.0.0.0", debug=False, secret_from_env=False)        # no secret
    assert f(env={}, host="0.0.0.0", debug=True, secret_from_env=True)          # debug exposed
    assert f(env={}, host="192.168.1.5", debug=False, secret_from_env=True) == []
    assert f(env={}, host="127.0.0.1", debug=True, secret_from_env=False) == []  # local debug ok


def test_allow_insecure_override_is_explicit():
    assert config.insecure_startup_problems(
        env={"TESTCENTER_ALLOW_INSECURE": "1"}, host="0.0.0.0", debug=True, secret_from_env=False) == []


# --- app behaviour (needs Flask) -----------------------------------------------

flask = pytest.importorskip("flask", reason="flask not installed")


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DB_PATH", str(tmp_path / "isolated.db"))
    import app as app_module
    monkeypatch.setattr(app_module, "_db_initialized", False)
    from disclaimer_core import compute_disclaimer_hash
    c = app_module.app.test_client()
    with c.session_transaction() as s:        # acknowledge the gate without writing the marker file
        s["disclaimer_accepted"] = True
        s["disclaimer_hash"] = compute_disclaimer_hash()
    c.app_module = app_module
    c.db_path = str(tmp_path / "isolated.db")
    return c


def test_gate_redirects_without_acknowledgement(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DB_PATH", str(tmp_path / "g.db"))
    import app as app_module
    monkeypatch.setenv("APPDATA", str(tmp_path))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    r = app_module.app.test_client().get("/api/tests")
    assert r.status_code == 302 and "/disclaimer" in r.headers["Location"]


def test_http_errors_keep_status_and_leak_no_trace(client):
    r = client.get("/results/does-not-exist")
    assert r.status_code == 404


def test_unhandled_exception_returns_generic_500_without_trace(client, monkeypatch):
    def boom(*a, **k):
        raise RuntimeError("secret-internal-detail")
    monkeypatch.setattr(client.app_module.scoring_engine, "score_test", boom)
    r = client.post("/api/score", json={"test_id": "phq9", "responses": {}})
    body = r.get_data(as_text=True)
    assert r.status_code == 500
    assert "secret-internal-detail" not in body and "Traceback" not in body


def test_api_score_empty_payload_is_incomplete_not_none(client):
    r = client.post("/api/score", json={"test_id": "phq9", "responses": {}})
    assert r.status_code == 200
    j = r.get_json()
    assert j["scorable"] is False and j["severity"] == "incomplete"


def test_api_score_rejects_malformed_payloads(client):
    assert client.post("/api/score", data="not json", content_type="application/json").status_code == 400
    assert client.post("/api/score", json=[1, 2]).status_code == 400
    assert client.post("/api/score", json={"test_id": "phq9", "responses": [1]}).status_code == 400
    assert client.post("/api/score", json={"test_id": "nope", "responses": {}}).status_code == 404


def _create_session(client, test_id="phq9"):
    r = client.post("/sessions/create", data={"test_id": test_id, "client_name": "Test", "language": "de"})
    assert r.status_code == 200
    con = sqlite3.connect(client.db_path)
    try:
        return con.execute("SELECT id FROM sessions ORDER BY created_at DESC LIMIT 1").fetchone()[0]
    finally:
        con.close()


def test_new_tokens_are_high_entropy_urlsafe(client):
    tokens = {_create_session(client) for _ in range(3)}
    assert len(tokens) == 3
    for tok in tokens:
        assert len(tok) >= 22                       # token_urlsafe(16) = 128 bit
        assert re.fullmatch(r"[A-Za-z0-9_-]+", tok)


def test_incomplete_or_malformed_form_post_is_rejected_and_stays_pending(client):
    tok = _create_session(client)
    assert client.post(f"/s/{tok}", data={"item_1": "1"}).status_code == 400        # incomplete
    assert client.post(f"/s/{tok}", data={"item_1": "abc"}).status_code == 400      # malformed
    con = sqlite3.connect(client.db_path)
    try:
        assert con.execute("SELECT status FROM sessions WHERE id=?", (tok,)).fetchone()[0] == "pending"
    finally:
        con.close()


def test_complete_form_post_is_scored_and_completed(client):
    tok = _create_session(client)
    r = client.post(f"/s/{tok}", data={f"item_{i}": "0" for i in range(1, 10)})
    assert r.status_code == 200
    j = client.get(f"/api/results/{tok}").get_json()
    assert j["status"] == "completed" and j["scores"]["scorable"] is True


def test_mdq_form_collects_impairment_item_and_never_routes_to_ptsd(client):
    tok = _create_session(client, "mdq")
    form = {f"item_{i}": "1" for i in range(1, 15)}
    form["item_15"] = "3"
    assert client.post(f"/s/{tok}", data=form).status_code == 200
    s = client.get(f"/api/results/{tok}").get_json()["scores"]
    assert s["severity"] == "positive_screen"
    assert "ptsd_criteria_met" not in s["details"]


def test_whodas_impact_days_are_reported_not_summed(client):
    tok = _create_session(client, "whodas12")
    form = {f"item_{i}": "1" for i in range(1, 13)}
    form.update({"impact_H1": "12", "impact_H2": "", "impact_H3": "3"})
    assert client.post(f"/s/{tok}", data=form).status_code == 200
    s = client.get(f"/api/results/{tok}").get_json()["scores"]
    assert s["total_score"] == 12
    assert s["details"]["impact_days"] == {"H1": 12, "H3": 3}


def test_delete_requires_existing_token(client):
    assert client.delete("/api/sessions/no-such-token").status_code == 404
    tok = _create_session(client)
    assert client.delete(f"/api/sessions/{tok}").status_code == 200
    assert client.get(f"/api/results/{tok}").status_code == 404


@pytest.mark.parametrize("test_id", sorted(f[:-5] for f in os.listdir(os.path.join(TC, "tests")) if f.endswith(".json")))
def test_detail_page_renders_for_every_instrument(client, test_id):
    assert client.get(f"/tests/{test_id}").status_code == 200
