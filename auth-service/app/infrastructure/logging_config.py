import json
import logging
import os
import sys
from datetime import datetime, timezone

APP_LOGGER_NAME = "labconnect.app"
SECURITY_LOGGER_NAME = "labconnect.security"

app_logger = logging.getLogger(APP_LOGGER_NAME)
security_logger = logging.getLogger(SECURITY_LOGGER_NAME)


class JsonFormatter(logging.Formatter):
    def __init__(self, service: str) -> None:
        super().__init__()
        self.service = service

    def format(self, record: logging.LogRecord) -> str:
        payload = {
            "timestamp": datetime.fromtimestamp(record.created, timezone.utc).isoformat(),
            "level": record.levelname,
            "service": self.service,
            "logger": record.name,
            "message": record.getMessage(),
        }
        fields = getattr(record, "fields", None)
        if fields:
            payload.update(fields)
        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)
        return json.dumps(payload, ensure_ascii=False, default=str)


def configure_logging(service: str) -> None:
    root = logging.getLogger()
    if any(getattr(handler, "_labconnect", False) for handler in root.handlers):
        return
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JsonFormatter(service))
    handler._labconnect = True
    root.addHandler(handler)
    root.setLevel(os.getenv("LOG_LEVEL", "INFO").upper())


def log_security_event(action: str, fields: dict) -> None:
    level = logging.INFO if fields.get("result") == "success" else logging.WARNING
    security_logger.log(level, action, extra={"fields": fields})


def log_app_event(event: str, **fields) -> None:
    app_logger.info(event, extra={"fields": fields})
