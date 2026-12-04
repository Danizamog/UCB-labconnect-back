import os

os.environ.setdefault("SECRET_KEY", "test-secret-key-for-registration-tests")
os.environ["POCKETBASE_URL"] = ""

from fastapi.testclient import TestClient

from app.application.container import user_repository
from app.main import app

PASSWORD = "Registro2026!seguro"


def _payload(email: str, **overrides) -> dict:
    body = {
        "first_name": "Pedro",
        "last_name": "Mamani",
        "institution": "Empresa Particular",
        "email": email,
        "password": PASSWORD,
        "password_confirm": PASSWORD,
    }
    body.update(overrides)
    return body


def test_external_registration_creates_active_guest_and_returns_session():
    client = TestClient(app)
    email = "pedro.mamani@gmail.com"

    response = client.post("/v1/auth/register", json=_payload(email))

    assert response.status_code == 201
    user = user_repository.get_by_username(email)
    assert user.is_active is True
    assert user.role == "Invitado"
    assert user.name == "Pedro Mamani"
    me = client.get("/v1/users/me", headers={"Authorization": f"Bearer {response.json()['access_token']}"})
    assert me.status_code == 200


def test_email_is_normalized_to_lowercase():
    client = TestClient(app)

    response = client.post("/v1/auth/register", json=_payload("Rosa.Vidal@Hotmail.COM", first_name="Rosa", last_name="Vidal"))

    assert response.status_code == 201
    assert user_repository.get_by_username("rosa.vidal@hotmail.com") is not None


def test_registered_account_can_login_with_same_password():
    client = TestClient(app)
    email = "login.externo@outlook.com"
    client.post("/v1/auth/register", json=_payload(email))

    login = client.post("/v1/auth/login", json={"username": email, "password": PASSWORD})

    assert login.status_code == 200


def test_university_email_cannot_register_and_is_sent_to_google():
    client = TestClient(app)

    response = client.post("/v1/auth/register", json=_payload("alguien@ucb.edu.bo"))

    assert response.status_code == 400
    assert "Google institucional" in response.json()["detail"]
    assert user_repository.get_by_username("alguien@ucb.edu.bo") is None


def test_university_email_with_different_case_is_also_rejected():
    client = TestClient(app)

    response = client.post("/v1/auth/register", json=_payload("Alguien@UCB.EDU.BO"))

    assert response.status_code == 400


def test_lookalike_domain_is_a_valid_external_email():
    client = TestClient(app)

    response = client.post("/v1/auth/register", json=_payload("persona@ucb.edu.bo.evil.com", first_name="Persona", last_name="Externa"))

    assert response.status_code == 201


def test_rejects_invalid_email_format():
    client = TestClient(app)

    for bad in ("no-es-correo", "sin@dominio", "dos@@arroba.com", "con espacio@gmail.com"):
        response = client.post("/v1/auth/register", json=_payload(bad))
        assert response.status_code == 400, bad


def test_rejects_weak_password_with_policy_message():
    client = TestClient(app)

    response = client.post(
        "/v1/auth/register",
        json=_payload("debil@gmail.com", password="sinmayusculas2026!", password_confirm="sinmayusculas2026!"),
    )

    assert response.status_code == 400
    assert "mayuscula" in response.json()["detail"]
    assert user_repository.get_by_username("debil@gmail.com") is None


def test_rejects_password_confirmation_mismatch():
    client = TestClient(app)

    response = client.post("/v1/auth/register", json=_payload("confirma@gmail.com", password_confirm="OtraClave2026!x"))

    assert response.status_code == 400
    assert response.json()["detail"] == "La confirmacion no coincide"


def test_duplicate_registration_is_rejected():
    client = TestClient(app)
    email = "duplicado@gmail.com"
    client.post("/v1/auth/register", json=_payload(email))

    response = client.post("/v1/auth/register", json=_payload(email))

    assert response.status_code == 400
    assert "Ya existe una cuenta" in response.json()["detail"]


def test_old_payload_with_user_type_fields_is_still_accepted_but_ignored():
    client = TestClient(app)

    response = client.post(
        "/v1/auth/register",
        json={**_payload("compat@gmail.com"), "user_type": "docente", "second_last_name": ""},
    )

    assert response.status_code == 201
    assert user_repository.get_by_username("compat@gmail.com").role == "Invitado"


def test_registration_failure_in_storage_returns_503(monkeypatch):
    def broken(*_args, **_kwargs):
        raise RuntimeError("PocketBase caido")

    monkeypatch.setattr(user_repository, "save_with_password", broken)
    client = TestClient(app)

    response = client.post("/v1/auth/register", json=_payload("almacen.caido@gmail.com"))

    assert response.status_code == 503
