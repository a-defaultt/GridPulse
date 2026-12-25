import sys
import types

import pytest

import run
import src.config as config


@pytest.fixture
def pipeline_calls(monkeypatch):
    calls = []
    fake_main = types.ModuleType("src.main")
    fake_main.run_pipeline = lambda **kwargs: calls.append(kwargs)
    monkeypatch.setitem(sys.modules, "src.main", fake_main)
    monkeypatch.setattr(run, "setup_logging", lambda level: None)
    return calls


def _run(monkeypatch, *argv):
    monkeypatch.setattr(sys, "argv", ["run.py", "--edition", "daily", *argv])
    run.main()


@pytest.mark.parametrize("argv", [["--test-email"], ["--test-email", ""], ["--test-email", "  "]])
def test_test_email_without_any_address_never_reaches_the_pipeline(monkeypatch, pipeline_calls, argv):
    # a falsy recipient would make the pipeline mail the whole EMAIL_TO list
    monkeypatch.setattr(config, "TEST_EMAIL_TO", "")

    with pytest.raises(SystemExit) as exc:
        _run(monkeypatch, *argv)

    assert exc.value.code == 2
    assert pipeline_calls == []


def test_test_email_falls_back_to_the_configured_recipient(monkeypatch, pipeline_calls):
    monkeypatch.setattr(config, "TEST_EMAIL_TO", "me@example.com")
    _run(monkeypatch, "--test-email")
    assert pipeline_calls[0]["test_recipient"] == "me@example.com"


def test_test_email_prefers_the_address_on_the_command_line(monkeypatch, pipeline_calls):
    monkeypatch.setattr(config, "TEST_EMAIL_TO", "me@example.com")
    _run(monkeypatch, "--test-email", "other@example.com")
    assert pipeline_calls[0]["test_recipient"] == "other@example.com"


def test_a_normal_run_has_no_test_recipient(monkeypatch, pipeline_calls):
    _run(monkeypatch)
    assert pipeline_calls[0]["test_recipient"] is None
