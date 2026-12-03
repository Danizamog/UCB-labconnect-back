import os

os.environ.setdefault("SECRET_KEY", "test-secret-key-for-password-policy-rules")
os.environ["POCKETBASE_URL"] = ""

from datetime import datetime, timedelta, timezone

from fastapi.testclient import TestClient

from app.application.container import user_repository
from app.domain.password_policy import PASSWORD_LIFETIME_DAYS
from app.infrastructure.security.token_provider import decode_token
from app.main import app

P1 = "Politica2026!uno"
P2 = "Politica2026!dos"
P3 = "Politica2026!tres"
P4 = "Politica2026!cuatro"
P5 = "Politica2026!cinco"
P6 = "Politica2026!seis"


def _register(client: TestClient, first_name: str, password: str) -> str:
    response = client.post(
        "/v1/auth/register",
        json={
            "user_type": "estudiante",
            "first_name": first_name,
            "last_name": "Regla",
            "second_last_name": "",
            "institution": "Universidad Catolica Boliviana",
            "email": None,
            "password": password,
            "password_confirm": password,
        },
    )
    assert response.status_code == 201, response.text
    return decode_token(response.json()["access_token"])["sub"]


def _login(client: TestClient, email: str, password: str) -> str:
    response = client.post("/v1/auth/login", json={"username": email, "password": password})
    assert response.status_code == 200, response.text
    return response.json()["access_token"]


def _change(client: TestClient, token: str, current: str, new: str):
    return client.post(
        "/v1/auth/change-password",
        headers={"Authorization": f"Bearer {token}"},
        json={"current_password": current, "new_password": new, "new_password_confirm": new},
    )


def test_new_account_gets_180_day_expiry_and_history_entry():
    client = TestClient(app)
    email = _register(client, "Vigencia", P1)

    user = user_repository.get_by_username(email)
    changed = datetime.fromisoformat(user.password_changed_at)
    expires = datetime.fromisoformat(user.password_expires_at)
    assert expires - changed == timedelta(days=PASSWORD_LIFETIME_DAYS)
    assert len(user_repository.list_password_hashes(user.id, 10)) == 1


def test_expired_password_forces_change_without_blocking_account():
    client = TestClient(app)
    email = _register(client, "Vencida", P1)
    user = user_repository.get_by_username(email)
    user.password_expires_at = (datetime.now(timezone.utc) - timedelta(days=1)).isoformat()
    user_repository.save(user)

    token = _login(client, email, P1)

    claims = decode_token(token)
    assert claims["must_change_password"] is True
    assert user_repository.get_by_username(email).is_active is True
    changed = _change(client, token, P1, P2)
    assert changed.status_code in (200, 204)
    refreshed = user_repository.get_by_username(email)
    assert datetime.fromisoformat(refreshed.password_expires_at) > datetime.now(timezone.utc) + timedelta(days=PASSWORD_LIFETIME_DAYS - 1)


def test_history_rejects_last_five_and_accepts_older_passwords():
    client = TestClient(app)
    email = _register(client, "Historial", P1)
    current = P1
    for new in (P2, P3, P4, P5, P6):
        token = _login(client, email, current)
        assert _change(client, token, current, new).status_code in (200, 204)
        current = new

    token = _login(client, email, current)
    assert _change(client, token, current, P2).status_code == 409
    assert _change(client, token, current, P4).status_code == 409
    assert _change(client, token, current, P1).status_code in (200, 204)


def test_three_failed_logins_still_lock_the_account():
    client = TestClient(app)
    email = _register(client, "Bloqueo", P1)

    first = client.post("/v1/auth/login", json={"username": email, "password": "Incorrecta2026!x"})
    second = client.post("/v1/auth/login", json={"username": email, "password": "Incorrecta2026!x"})
    third = client.post("/v1/auth/login", json={"username": email, "password": "Incorrecta2026!x"})

    assert first.status_code == 401
    assert second.status_code == 401
    assert third.status_code == 423
    blocked = client.post("/v1/auth/login", json={"username": email, "password": P1})
    assert blocked.status_code == 423
