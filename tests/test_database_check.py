import time
from pathlib import Path

import pytest

TESTS_DIR = Path(__file__).parent
# Nothing listens on port 1, so the connection is refused at once.
UNREACHABLE_URL = "postgresql://signals:not-a-real-password@127.0.0.1:1/signals"


def run_suite(pytester: pytest.Pytester, monkeypatch, *paths: str):
    monkeypatch.setenv("TEST_DATABASE_URL", UNREACHABLE_URL)
    started = time.monotonic()
    result = pytester.runpytest_subprocess(
        *(str(TESTS_DIR / path) for path in paths),
        "-p",
        "no:cacheprovider",
        f"--rootdir={TESTS_DIR.parent}",
        timeout=60,
    )
    return result, time.monotonic() - started


def test_suite_stops_at_once_when_postgres_is_unreachable(pytester, monkeypatch):
    result, elapsed = run_suite(pytester, monkeypatch, "test_post_signal.py")

    output = result.stdout.str() + result.stderr.str()
    assert result.ret != 0
    assert elapsed < 30
    assert "TEST_DATABASE_URL" in output
    assert (
        "docker run --rm -d --name vans-signals-test-pg -e POSTGRES_USER=signals "
        "-e POSTGRES_PASSWORD=signals -e POSTGRES_DB=signals -p 55432:5432 postgres:16"
    ) in output
    assert "not-a-real-password" not in output
    result.assert_outcomes()


def test_tests_without_postgres_still_run_when_postgres_is_unreachable(pytester, monkeypatch):
    result, _ = run_suite(pytester, monkeypatch, "test_slack_webhook.py")

    assert result.ret == 0
    assert result.parseoutcomes()["passed"] > 0
