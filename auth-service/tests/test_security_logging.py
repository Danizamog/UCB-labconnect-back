import json
import logging

from app.infrastructure.logging_config import JsonFormatter, SECURITY_LOGGER_NAME, log_security_event
from app.interfaces.http import router as auth_router_module


def _format(record_message: str, fields: dict) -> dict:
    record = logging.LogRecord("labconnect.security", logging.INFO, __file__, 1, record_message, None, None)
    record.fields = fields
    return json.loads(JsonFormatter("auth-service").format(record))


def test_json_formatter_includes_service_and_security_fields():
    payload = _format("auth.login.failed", {"action": "auth.login.failed", "result": "failed"})

    assert payload["service"] == "auth-service"
    assert payload["level"] == "INFO"
    assert payload["message"] == "auth.login.failed"
    assert payload["result"] == "failed"


def test_audit_event_is_logged_even_when_persistence_fails(monkeypatch, caplog):
    class BrokenRepository:
        def create_security_record(self, collection, record):
            raise RuntimeError("pocketbase unavailable")

    monkeypatch.setattr(auth_router_module, "user_repository", BrokenRepository())

    with caplog.at_level(logging.INFO, logger=SECURITY_LOGGER_NAME):
        auth_router_module._audit("auth.account.locked", actor_email="user@ucb.edu.bo", result="failed", reason="three_failed_logins")

    records = [record for record in caplog.records if record.name == SECURITY_LOGGER_NAME]
    assert len(records) == 1
    assert records[0].levelno == logging.WARNING
    assert records[0].fields["action"] == "auth.account.locked"
    assert records[0].fields["actor_email"] == "user@ucb.edu.bo"


def test_security_event_never_includes_password_fields(caplog):
    with caplog.at_level(logging.INFO, logger=SECURITY_LOGGER_NAME):
        log_security_event("auth.password.changed", {"action": "auth.password.changed", "result": "success"})

    fields = caplog.records[-1].fields
    assert not any("password" in key.lower() for key in fields)
