import os

os.environ.setdefault("SECRET_KEY", "test-secret-key-for-security-registries")
os.environ["POCKETBASE_URL"] = ""

import itertools

import pytest
from fastapi.testclient import TestClient

from app.application.container import user_repository
from app.domain.entities.user import User
from app.main import app

PASSWORD = "Registros2026!seguro"
_counter = itertools.count(1)

RISK_VIEW = "consultar_matriz_riesgos"
RISK_EDIT = "gestionar_matriz_riesgos"
INCIDENT_VIEW = "consultar_incidentes_seguridad"
INCIDENT_EDIT = "registrar_incidentes_seguridad"

RISK = {
    "asset": "API Gateway",
    "threat": "Cabeceras de seguridad faltantes",
    "consequence": "MIME-sniffing",
    "probability": 4,
    "impact": 3,
    "treatment": "Reducir",
    "controls": "Middleware con nosniff",
    "control_type": "P",
    "control_level": "A",
    "control_frequency": "PT",
    "residual_probability": 1,
    "residual_impact": 2,
}

INCIDENT = {
    "description": "Errores 500 en roles",
    "occurred_at": "2026-12-02",
    "resolved_at": "2026-12-03",
    "affected_assets": "role-service",
    "typology": "8. Mal funcionamiento del software",
    "threat": "Dependencia caida",
    "impact": "Medio",
    "urgency": "Media",
    "solution_applied": "Credenciales corregidas",
}


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


def _headers(client: TestClient, permissions: list[str]) -> dict:
    email = f"registro.{next(_counter)}@ucb.edu.bo"
    user_repository.save_with_password(
        User(username=email, name="Auditor Registros", role="OSI - Auditor de Seguridad", is_active=True,
             auth_provider="local", permissions=permissions),
        PASSWORD,
    )
    login = client.post("/v1/auth/login", json={"username": email, "password": PASSWORD})
    assert login.status_code == 200, login.text
    return {"Authorization": f"Bearer {login.json()['access_token']}"}


def test_users_without_permission_cannot_touch_either_registry(client):
    headers = _headers(client, [])

    for path, body in (("/v1/security/risk-matrix", RISK), ("/v1/security/incident-register", INCIDENT)):
        assert client.get(path, headers=headers).status_code == 403
        assert client.post(path, headers=headers, json=body).status_code == 403
        assert client.put(f"{path}/abc", headers=headers, json=body).status_code == 403
        assert client.delete(f"{path}/abc", headers=headers).status_code == 403


def test_unauthenticated_requests_are_rejected(client):
    assert client.get("/v1/security/risk-matrix").status_code in (401, 403)
    assert client.post("/v1/security/incident-register", json=INCIDENT).status_code in (401, 403)


def test_viewer_can_read_but_not_write(client):
    headers = _headers(client, [RISK_VIEW, INCIDENT_VIEW])

    assert client.get("/v1/security/risk-matrix", headers=headers).status_code == 200
    assert client.get("/v1/security/incident-register", headers=headers).status_code == 200
    assert client.post("/v1/security/risk-matrix", headers=headers, json=RISK).status_code == 403
    assert client.post("/v1/security/incident-register", headers=headers, json=INCIDENT).status_code == 403


def test_risk_create_computes_levels_on_the_server(client):
    headers = _headers(client, [RISK_VIEW, RISK_EDIT])
    forged = {**RISK, "inherent_score": 1, "inherent_level": "Bajo", "created_by": "otro@ucb.edu.bo"}

    created = client.post("/v1/security/risk-matrix", headers=headers, json=forged)

    assert created.status_code == 201
    body = created.json()
    assert body["inherent_score"] == 12 and body["inherent_level"] == "Alto"
    assert body["residual_score"] == 2 and body["residual_level"] == "Bajo"
    assert body["created_by"].startswith("registro.") and body["created_by"] != "otro@ucb.edu.bo"
    listed = client.get("/v1/security/risk-matrix", headers=headers).json()
    assert any(item["id"] == body["id"] for item in listed)


def test_risk_update_and_delete_flow(client):
    headers = _headers(client, [RISK_VIEW, RISK_EDIT])
    entry_id = client.post("/v1/security/risk-matrix", headers=headers, json=RISK).json()["id"]

    updated = client.put(f"/v1/security/risk-matrix/{entry_id}", headers=headers, json={**RISK, "probability": 5, "impact": 5})

    assert updated.status_code == 200
    assert updated.json()["inherent_level"] == "Extremo"
    assert client.delete(f"/v1/security/risk-matrix/{entry_id}", headers=headers).status_code == 204
    assert client.delete(f"/v1/security/risk-matrix/{entry_id}", headers=headers).status_code == 404
    assert client.put(f"/v1/security/risk-matrix/{entry_id}", headers=headers, json=RISK).status_code == 404


@pytest.mark.parametrize("override", [
    {"probability": 6}, {"probability": 0}, {"impact": 9}, {"residual_probability": 0},
    {"treatment": "Ignorar"}, {"control_type": "X"}, {"asset": "a"}, {"threat": ""},
])
def test_risk_validation_rejects_bad_values(client, override):
    headers = _headers(client, [RISK_EDIT])

    response = client.post("/v1/security/risk-matrix", headers=headers, json={**RISK, **override})

    assert response.status_code == 422


@pytest.mark.parametrize("bad_id", ['x" || id != "', "..%2F..%2Fusers", "a" * 60, "id con espacio"])
def test_entry_id_cannot_carry_injection_or_path_traversal(client, bad_id):
    headers = _headers(client, [RISK_EDIT, INCIDENT_EDIT])

    assert client.delete(f"/v1/security/risk-matrix/{bad_id}", headers=headers).status_code in (404, 422)
    assert client.put(f"/v1/security/incident-register/{bad_id}", headers=headers, json=INCIDENT).status_code in (404, 422)


@pytest.mark.parametrize("impact,urgency,expected", [
    ("Alto", "Alta", "Crítico"), ("Alto", "Media", "Crítico"), ("Medio", "Alta", "Crítico"),
    ("Medio", "Media", "Moderado"), ("Alto", "Baja", "Moderado"), ("Bajo", "Alta", "Moderado"),
    ("Medio", "Baja", "Leve"), ("Bajo", "Media", "Leve"), ("Bajo", "Baja", "Leve"),
])
def test_incident_criticality_follows_the_class_table(client, impact, urgency, expected):
    headers = _headers(client, [INCIDENT_VIEW, INCIDENT_EDIT])

    created = client.post("/v1/security/incident-register", headers=headers,
                          json={**INCIDENT, "impact": impact, "urgency": urgency})

    assert created.status_code == 201
    assert created.json()["criticality"] == expected


def test_incident_validation_rules(client):
    headers = _headers(client, [INCIDENT_EDIT])
    path = "/v1/security/incident-register"

    assert client.post(path, headers=headers, json={**INCIDENT, "typology": "inventada"}).status_code == 422
    assert client.post(path, headers=headers, json={**INCIDENT, "occurred_at": "no-es-fecha"}).status_code == 422
    assert client.post(path, headers=headers, json={**INCIDENT, "impact": "Enorme"}).status_code == 422
    assert client.post(path, headers=headers, json={**INCIDENT, "occurred_at": "2026-12-05", "resolved_at": "2026-12-01"}).status_code == 422
    assert client.post(path, headers=headers, json={**INCIDENT, "resolved_at": ""}).status_code == 201


def test_incident_update_and_delete_flow(client):
    headers = _headers(client, [INCIDENT_VIEW, INCIDENT_EDIT])
    path = "/v1/security/incident-register"
    entry_id = client.post(path, headers=headers, json=INCIDENT).json()["id"]

    updated = client.put(f"{path}/{entry_id}", headers=headers, json={**INCIDENT, "impact": "Alto", "urgency": "Alta"})

    assert updated.status_code == 200 and updated.json()["criticality"] == "Crítico"
    assert client.delete(f"{path}/{entry_id}", headers=headers).status_code == 204
    assert all(item["id"] != entry_id for item in client.get(path, headers=headers).json())


def test_every_write_is_recorded_in_the_security_audit(client):
    headers = _headers(client, [RISK_EDIT, INCIDENT_EDIT])
    risk_id = client.post("/v1/security/risk-matrix", headers=headers, json=RISK).json()["id"]
    client.put(f"/v1/security/risk-matrix/{risk_id}", headers=headers, json=RISK)
    client.delete(f"/v1/security/risk-matrix/{risk_id}", headers=headers)
    incident_id = client.post("/v1/security/incident-register", headers=headers, json=INCIDENT).json()["id"]

    actions = {item["action"] for item in user_repository.list_security_records("security_audit_event", 1, 200)}

    assert {"security.risk.created", "security.risk.updated", "security.risk.deleted", "security.incident.created"} <= actions
    targets = {item["target_id"] for item in user_repository.list_security_records("security_audit_event", 1, 200)}
    assert incident_id in targets


def test_storage_failure_returns_503_without_leaking_details(client, monkeypatch):
    headers = _headers(client, [RISK_VIEW, RISK_EDIT])

    def broken(*_args, **_kwargs):
        raise RuntimeError("PocketBase https://interno.local rechazo las credenciales")

    monkeypatch.setattr(user_repository, "list_registry_records", broken)
    monkeypatch.setattr(user_repository, "save_registry_record", broken)

    listing = client.get("/v1/security/risk-matrix", headers=headers)
    saving = client.post("/v1/security/risk-matrix", headers=headers, json=RISK)

    assert listing.status_code == saving.status_code == 503
    assert "interno" not in listing.text and "credenciales" not in saving.text


def test_repository_refuses_collections_outside_the_allow_list():
    with pytest.raises(ValueError):
        user_repository.list_registry_records("users")
    with pytest.raises(ValueError):
        user_repository.save_registry_record("security_audit_event", {"x": 1})


def test_admin_audit_events_record_the_actor_email(client):
    actor_headers = _headers(client, ["desbloquear_usuarios", "reiniciar_credenciales", "dar_baja_usuarios"])
    target_email = f"objetivo.{next(_counter)}@ucb.edu.bo"
    target = user_repository.save_with_password(
        User(username=target_email, name="Objetivo", role="Invitado", is_active=True, auth_provider="local"), PASSWORD)

    assert client.post(f"/v1/users/{target.id}/unlock", headers=actor_headers).status_code == 200

    unlocked = [e for e in user_repository.list_security_records("security_audit_event", 1, 200)
                if e["action"] == "auth.account.unlocked" and e["target_id"] == target.id]
    assert unlocked and unlocked[0]["actor_email"].startswith("registro.")
