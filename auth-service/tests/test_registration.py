import os

os.environ.setdefault("SECRET_KEY", "test-secret-key-for-registration-tests")
os.environ["POCKETBASE_URL"] = ""

from fastapi.testclient import TestClient

from app.application.container import user_repository
from app.main import app

PASSWORD = "Registro2026!seguro"


def _payload(**overrides) -> dict:
    body = {
        "user_type": "estudiante",
        "first_name": "Ana",
        "last_name": "Quispe",
        "second_last_name": "",
        "institution": "Universidad Catolica Boliviana",
        "email": None,
        "password": PASSWORD,
        "password_confirm": PASSWORD,
    }
    body.update(overrides)
    return body


def test_student_gets_name_surname_institutional_email_and_guest_session():
    client = TestClient(app)

    response = client.post("/v1/auth/register", json=_payload(first_name="Lucia", last_name="Ortiz", user_type="estudiante"))

    assert response.status_code == 201
    user = user_repository.get_by_username("lucia.ortiz@ucb.edu.bo")
    assert user is not None
    assert user.role == "Invitado"
    assert user.is_active is True
    me = client.get("/v1/users/me", headers={"Authorization": f"Bearer {response.json()['access_token']}"})
    assert me.status_code == 200


def test_student_duplicate_uses_second_surname_initial():
    client = TestClient(app)
    client.post("/v1/auth/register", json=_payload(first_name="Marco", last_name="Flores", second_last_name="Soto"))

    response = client.post("/v1/auth/register", json=_payload(first_name="Marco", last_name="Flores", second_last_name="Mendez"))

    assert response.status_code == 201
    assert user_repository.get_by_username("marco.floress@ucb.edu.bo") is None
    assert user_repository.get_by_username("marco.flores@ucb.edu.bo") is not None
    assert user_repository.get_by_username("marco.floresm@ucb.edu.bo") is not None


def test_student_duplicate_without_second_surname_asks_for_it():
    client = TestClient(app)
    client.post("/v1/auth/register", json=_payload(first_name="Diego", last_name="Lima", second_last_name="Rios"))

    response = client.post("/v1/auth/register", json=_payload(first_name="Diego", last_name="Lima", second_last_name=""))

    assert response.status_code == 400
    assert "segundo apellido" in response.json()["detail"]


def test_accents_and_enye_are_removed_from_generated_email():
    client = TestClient(app)

    response = client.post("/v1/auth/register", json=_payload(first_name="José", last_name="Ñuñez", user_type="estudiante"))

    assert response.status_code == 201
    assert user_repository.get_by_username("jose.nunez@ucb.edu.bo") is not None


def test_teacher_gets_initial_of_first_name_plus_surname():
    client = TestClient(app)

    response = client.post("/v1/auth/register", json=_payload(user_type="docente", first_name="Carlos", last_name="Rojas"))

    assert response.status_code == 201
    assert user_repository.get_by_username("crojas@ucb.edu.bo") is not None


def test_teacher_duplicate_uses_second_surname_initial():
    client = TestClient(app)
    client.post("/v1/auth/register", json=_payload(user_type="docente", first_name="Elena", last_name="Vaca", second_last_name="Luna"))

    response = client.post(
        "/v1/auth/register",
        json=_payload(user_type="docente", first_name="Elena", last_name="Vaca", second_last_name="Paz"),
    )

    assert response.status_code == 201
    assert user_repository.get_by_username("evacap@ucb.edu.bo") is not None


def test_external_user_can_use_own_email():
    client = TestClient(app)

    response = client.post(
        "/v1/auth/register",
        json=_payload(user_type="externo", first_name="Pedro", last_name="Mamani", email="Pedro.Mamani@gmail.com"),
    )

    assert response.status_code == 201
    assert user_repository.get_by_username("pedro.mamani@gmail.com") is not None


def test_external_user_cannot_claim_institutional_domain():
    client = TestClient(app)

    response = client.post(
        "/v1/auth/register",
        json=_payload(user_type="externo", first_name="Rosa", last_name="Vidal", email="rosa.vidal@ucb.edu.bo"),
    )

    assert response.status_code == 400
    assert user_repository.get_by_username("rosa.vidal@ucb.edu.bo") is None


def test_external_user_needs_valid_email():
    client = TestClient(app)

    response = client.post(
        "/v1/auth/register",
        json=_payload(user_type="externo", first_name="Rosa", last_name="Vidal", email="no-es-correo"),
    )

    assert response.status_code == 400


def test_external_email_already_registered_is_rejected():
    client = TestClient(app)
    client.post(
        "/v1/auth/register",
        json=_payload(user_type="externo", first_name="Sara", last_name="Nina", email="sara.nina@hotmail.com"),
    )

    response = client.post(
        "/v1/auth/register",
        json=_payload(user_type="externo", first_name="Sara", last_name="Nina", email="sara.nina@hotmail.com"),
    )

    assert response.status_code == 400
    assert "Ya existe una cuenta" in response.json()["detail"]


def test_rejects_weak_password_with_policy_message():
    client = TestClient(app)

    response = client.post(
        "/v1/auth/register",
        json=_payload(first_name="Debil", last_name="Clave", password="sinmayusculas2026!", password_confirm="sinmayusculas2026!"),
    )

    assert response.status_code == 400
    assert "mayuscula" in response.json()["detail"]


def test_rejects_password_confirmation_mismatch():
    client = TestClient(app)

    response = client.post("/v1/auth/register", json=_payload(first_name="Confirma", last_name="Mal", password_confirm="OtraClave2026!x"))

    assert response.status_code == 400
    assert response.json()["detail"] == "La confirmacion no coincide"


def test_registration_failure_in_storage_returns_503(monkeypatch):
    def broken(*_args, **_kwargs):
        raise RuntimeError("PocketBase caido")

    monkeypatch.setattr(user_repository, "save_with_password", broken)
    client = TestClient(app)

    response = client.post("/v1/auth/register", json=_payload(first_name="Storage", last_name="Caido"))

    assert response.status_code == 503
