import os

os.environ.setdefault("SECRET_KEY", "test-secret-key-for-osi-audit-visibility")
os.environ["POCKETBASE_URL"] = ""

from fastapi.testclient import TestClient

from app.application.container import user_repository
from app.domain.entities.user import User
from app.main import app

OSI_EMAIL = "osi.verificacion@ucb.edu.bo"
PASSWORD = "Auditoria2026!seguro"


def _items(response_json):
    return response_json["items"] if isinstance(response_json, dict) else response_json


def test_osi_auditor_sees_registration_and_login_events():
    user_repository.save_with_password(
        User(
            username=OSI_EMAIL,
            name="OSI Auditor",
            role="OSI - Auditor de Seguridad",
            profile_type="staff",
            auth_provider="local",
            is_active=True,
            permissions=["consultar_auditoria_seguridad"],
        ),
        PASSWORD,
    )
    client = TestClient(app)
    login = client.post("/v1/auth/login", json={"username": OSI_EMAIL, "password": PASSWORD})
    assert login.status_code == 200
    registration = client.post(
        "/v1/auth/register",
        json={
            "user_type": "estudiante",
            "first_name": "Lucia",
            "last_name": "Auditoria",
            "second_last_name": "",
            "institution": "Universidad Catolica Boliviana",
            "email": None,
            "password": PASSWORD,
            "password_confirm": PASSWORD,
        },
    )
    assert registration.status_code == 201

    audit = client.get("/v1/security/audit-events", headers={"Authorization": f"Bearer {login.json()['access_token']}"})

    assert audit.status_code == 200
    actions = {item.get("action") for item in _items(audit.json())}
    assert "auth.account.registered" in actions
    assert "auth.login.succeeded" in actions


def test_user_without_audit_permission_cannot_read_audit_events():
    client = TestClient(app)
    registration = client.post(
        "/v1/auth/register",
        json={
            "user_type": "estudiante",
            "first_name": "Sin",
            "last_name": "Permiso",
            "second_last_name": "",
            "institution": "Universidad Catolica Boliviana",
            "email": None,
            "password": PASSWORD,
            "password_confirm": PASSWORD,
        },
    )
    assert registration.status_code == 201

    audit = client.get(
        "/v1/security/audit-events",
        headers={"Authorization": f"Bearer {registration.json()['access_token']}"},
    )

    assert audit.status_code == 403
