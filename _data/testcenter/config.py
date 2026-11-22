"""Configuration for the Diagnostic Testcenter."""
import os
import secrets

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TESTS_DIR = os.path.join(BASE_DIR, "tests")
SESSIONS_DIR = os.path.join(BASE_DIR, "sessions")
PDFS_DIR = os.path.join(BASE_DIR, "pdfs")
DB_PATH = os.path.join(BASE_DIR, "testcenter.db")

# Flask
# Secure defaults (DIAG-TC-SEC-001): no hard-coded secret (random per process
# unless TESTCENTER_SECRET is set) and loopback-only binding. Exposing the app
# beyond localhost requires an explicit TESTCENTER_HOST AND TESTCENTER_SECRET.
SECRET_FROM_ENV = bool(os.environ.get("TESTCENTER_SECRET"))
SECRET_KEY = os.environ.get("TESTCENTER_SECRET") or secrets.token_hex(32)
HOST = os.environ.get("TESTCENTER_HOST", "127.0.0.1")
PORT = int(os.environ.get("TESTCENTER_PORT", 5050))
DEBUG = os.environ.get("TESTCENTER_DEBUG", "false").lower() == "true"

_LOOPBACK_HOSTS = ("127.0.0.1", "localhost", "::1")


def insecure_startup_problems(env=os.environ, host=None, debug=None, secret_from_env=None):
    """Return a list of reasons why starting the server would be unsafe (empty = ok).

    Non-loopback binding needs an explicit secret and must not run in debug mode.
    TESTCENTER_ALLOW_INSECURE=1 suppresses the check (isolated tests only).
    The app has no user authentication: session tokens are bearer links, so
    non-local deployment additionally needs authentication/TLS in front of it.
    """
    if str(env.get("TESTCENTER_ALLOW_INSECURE", "")).lower() in ("1", "true", "yes"):
        return []
    host = HOST if host is None else host
    debug = DEBUG if debug is None else debug
    secret_from_env = SECRET_FROM_ENV if secret_from_env is None else secret_from_env
    problems = []
    if host not in _LOOPBACK_HOSTS:
        if not secret_from_env:
            problems.append("non-loopback host without TESTCENTER_SECRET")
        if debug:
            problems.append("debug mode on a non-loopback host")
    return problems

# Session link expiry in hours (0 = no expiry)
SESSION_EXPIRY_HOURS = int(os.environ.get("TESTCENTER_SESSION_EXPIRY", 72))

# Default language
DEFAULT_LANG = os.environ.get("TESTCENTER_LANG", "de")
