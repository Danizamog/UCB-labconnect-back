"""Colecciones de la matriz de riesgos y del registro de incidentes, con permisos para OSI y datos iniciales."""
import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from migrate_dual_auth import EnvironmentPocketBase, ROOT
from migrate_security_rbac import audit_fields, field

sys.path.insert(0, str(ROOT / "auth-service"))
from app.domain.security_registries import INCIDENT_COLLECTION, RISK_COLLECTION  # noqa: E402
from app.interfaces.http.schemas.registries import IncidentEntryIn, RiskEntryIn  # noqa: E402

OSI_ROLE = "OSI - Auditor de Seguridad"
NEW_OSI_PERMISSIONS = ["consultar_matriz_riesgos", "gestionar_matriz_riesgos", "registrar_incidentes_seguridad"]
SEED_ACTOR = "Datos iniciales del proyecto"
RULES = {name: None for name in ("listRule", "viewRule", "createRule", "updateRule", "deleteRule")}

COLLECTIONS = {
    RISK_COLLECTION: audit_fields([
        field("asset", "text", required=True, max=160), field("threat", "text", required=True, max=300),
        field("consequence", "text", required=True, max=400),
        field("probability", "number", required=True, min=1, max=5, onlyInt=True),
        field("impact", "number", required=True, min=1, max=5, onlyInt=True),
        field("treatment", "text", max=30), field("controls", "text", max=800),
        field("control_type", "text", max=10), field("control_level", "text", max=10),
        field("control_frequency", "text", max=10),
        field("residual_probability", "number", required=True, min=1, max=5, onlyInt=True),
        field("residual_impact", "number", required=True, min=1, max=5, onlyInt=True),
        field("created_by", "text", max=254), field("updated_by", "text", max=254),
    ]),
    INCIDENT_COLLECTION: audit_fields([
        field("description", "text", required=True, max=600), field("occurred_at", "text", required=True, max=40),
        field("resolved_at", "text", max=40), field("affected_assets", "text", required=True, max=300),
        field("typology", "text", required=True, max=160), field("threat", "text", required=True, max=300),
        field("impact", "text", required=True, max=10), field("urgency", "text", required=True, max=10),
        field("solution_applied", "text", max=800),
        field("created_by", "text", max=254), field("updated_by", "text", max=254),
    ]),
}


def risk(asset, threat, consequence, p, i, controls, kind, level, frequency, rp, ri):
    return {"asset": asset, "threat": threat, "consequence": consequence, "probability": p, "impact": i,
            "treatment": "Reducir", "controls": controls, "control_type": kind, "control_level": level,
            "control_frequency": frequency, "residual_probability": rp, "residual_impact": ri}


def incident(description, occurred, resolved, assets, typology, threat, impact, urgency, solution):
    return {"description": description, "occurred_at": occurred, "resolved_at": resolved, "affected_assets": assets,
            "typology": typology, "threat": threat, "impact": impact, "urgency": urgency, "solution_applied": solution}


SEEDS = {
    RISK_COLLECTION: (RiskEntryIn, [
        risk("API Gateway", "Cabeceras de seguridad faltantes (X-Content-Type-Options y Cross-Origin-Resource-Policy)",
             "MIME-sniffing y carga de recursos entre orígenes", 3, 2,
             "Middleware en el gateway que agrega nosniff y cross-origin a todas las respuestas", "P", "A", "PT", 1, 1),
        risk("role-service", "Errores 500 en /api/v1/roles por credenciales de PocketBase rechazadas",
             "Servicio de roles no disponible", 4, 2,
             "Credenciales corregidas y servicio reconectado; el endpoint responde 401 sin autenticación", "C", "M", "D", 1, 2),
        risk("Plataforma de usuarios", "Credenciales de superusuario y SECRET_KEY compartidos en el chat",
             "Acceso total a la base de datos y suplantación de sesiones", 3, 5,
             "Pendiente: rotar la contraseña del superusuario y el SECRET_KEY", "P", "M", "PT", 2, 5),
        risk("Plataforma de usuarios", "El registro revela si un correo ya tiene cuenta", "Enumeración de cuentas", 4, 3,
             "Pendiente: límite de intentos por IP en el registro", "P", "A", "PT", 4, 3),
        risk("Plataforma de usuarios", "Registro sin verificación del correo", "Cuentas creadas con correos ajenos", 4, 3,
             "Registro solo para externos con rol Invitado; los correos @ucb.edu.bo ingresan por Google institucional. "
             "Pendiente: enlace de verificación", "P", "A", "PT", 3, 2),
        risk("inventory-service y supply-reservation-service", "Inyección en filtros de PocketBase por ids sin escapar (OWASP A03)",
             "Lectura de registros ajenos al alterar la consulta", 3, 3,
             "Escape de los valores del usuario en los filtros, con pruebas de regresión", "P", "A", "PT", 1, 3),
        risk("Componentes de software", "Dependencias con vulnerabilidades conocidas (OWASP A06)",
             "Explotación de fallos conocidos en librerías", 4, 4,
             "Actualizados python-jose (role-service), requests (auth-service), dompurify y fflate (frontend). "
             "Persiste PYSEC-2026-4298 en python-jose, sin versión corregida", "P", "M", "PT", 2, 4),
        risk("auth-service", "Falta de pistas de auditoría de eventos de seguridad", "Inexistencia de trazabilidad de eventos", 3, 4,
             "Auditoría de eventos de seguridad en consola (JSON) y en security_audit_event, con el actor registrado",
             "D", "A", "PT", 1, 3),
        risk("reservation-service", "Falta de trazabilidad en operaciones de reserva", "Sin evidencia de reservas creadas o canceladas", 3, 3,
             "Logs de aplicación reservation.created y reservation.cancelled", "D", "A", "PT", 2, 2),
        risk("Inventario, roles e insumos", "Falta de trazabilidad en préstamos, cambios de roles y reservas de insumos",
             "Sin evidencia de operaciones críticas", 3, 3,
             "Pendiente: logs de aplicación en inventory-service, role-service y supply-reservation-service", "D", "A", "PT", 3, 3),
    ]),
    INCIDENT_COLLECTION: (IncidentEntryIn, [
        incident("Errores 500 en /api/v1/roles por credenciales de PocketBase rechazadas", "2026-12-02", "2026-12-03",
                 "role-service; API Gateway", "8. Mal funcionamiento del software", "Dependencia caída por credenciales inválidas",
                 "Medio", "Media", "Credenciales de PocketBase corregidas. Re-escaneo ZAP sin errores 500"),
        incident("ZAP detecta cabecera X-Content-Type-Options ausente", "2026-12-02", "2026-12-03", "API Gateway",
                 "17. Configuración débil en servidores", "MIME-sniffing", "Bajo", "Baja",
                 "Middleware de cabeceras en el gateway. Re-escaneo sin alerta"),
        incident("ZAP detecta cabecera Cross-Origin-Resource-Policy ausente", "2026-12-02", "2026-12-03", "API Gateway",
                 "17. Configuración débil en servidores", "Carga de recursos entre orígenes", "Bajo", "Baja",
                 "Middleware con cross-origin. Re-escaneo sin alerta"),
        incident("Credenciales de superusuario de PocketBase y SECRET_KEY compartidos en el chat", "2026-12-02", "",
                 "PocketBase; auth-service", "13. Violaciones en la confidencialidad e integridad de la información",
                 "Divulgación de credenciales", "Alto", "Alta", "Pendiente: rotar la contraseña del superusuario y el SECRET_KEY"),
        incident("Credenciales de PocketBase rechazadas; auth-service y role-service sin conexión a la base", "2026-12-03", "2026-12-03",
                 "auth-service; role-service", "1. Pérdida de servicio", "Credenciales inválidas", "Alto", "Alta",
                 "Credenciales vigentes restauradas; readiness 200"),
        incident("El registro revela si un correo ya tiene cuenta", "2026-12-02", "", "auth-service (registro)",
                 "13. Violaciones en la confidencialidad e integridad de la información", "Enumeración de cuentas",
                 "Medio", "Media", "Pendiente: límite de intentos por IP"),
        incident("Registro sin verificación del correo", "2026-12-02", "", "auth-service (registro)",
                 "15. Accesos no autorizados exitosos", "Cuentas con correos ajenos", "Medio", "Media",
                 "Registro solo para externos con rol Invitado. Pendiente: enlace de verificación"),
        incident("Filtros de PocketBase armados con ids sin escapar (inyección, OWASP A03)", "2026-12-04", "2026-12-04",
                 "inventory-service; supply-reservation-service",
                 "13. Violaciones en la confidencialidad e integridad de la información", "Inyección en filtros de consulta",
                 "Medio", "Media", "Se escapan los valores del usuario en los filtros, con pruebas de regresión"),
        incident("Dependencias vulnerables: dompurify (alta), fflate, python-jose 3.3.0 y requests 2.32.3 (OWASP A06)",
                 "2026-12-04", "2026-12-04", "frontend; role-service; auth-service", "17. Configuración débil en servidores",
                 "Explotación de librerías con fallos conocidos", "Alto", "Media",
                 "npm audit fix (0 vulnerabilidades en producción) y actualización de python-jose y requests. "
                 "Persiste PYSEC-2026-4298 en python-jose, sin versión corregida"),
    ]),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--env-file", type=Path, default=ROOT / ".env")
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--sin-datos-iniciales", action="store_true")
    options = parser.parse_args()
    validated = {name: [model(**item).model_dump() for item in items] for name, (model, items) in SEEDS.items()}
    pb = EnvironmentPocketBase(options.env_file.resolve())
    existing = {name: pb.collection(name) for name in COLLECTIONS}
    roles = pb.records(pb.roles_collection)
    osi = next((role for role in roles if role.get("name") == OSI_ROLE), None)
    if osi is None:
        raise RuntimeError(f"No se encontro el rol {OSI_ROLE}")
    current_permissions = list(osi.get("permisos") or [])
    missing_permissions = [item for item in NEW_OSI_PERMISSIONS if item not in current_permissions]
    counts = {name: (len(pb.records(name)) if existing[name] else 0) for name in COLLECTIONS}
    summary = {
        "crear_colecciones": [name for name, value in existing.items() if not value],
        "permisos_osi_nuevos": missing_permissions,
        "registros_iniciales": {name: len(items) for name, items in validated.items()
                                if counts[name] == 0 and not options.sin_datos_iniciales},
        "usuarios_modificados": 0, "roles_modificados": 1 if missing_permissions else 0,
    }
    if not options.apply:
        print(json.dumps(summary, ensure_ascii=False)); return
    backup = ROOT / ".backups" / ("security_registries_" + datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S_%f") + ".json")
    backup.parent.mkdir(exist_ok=True)
    backup.write_text(json.dumps({"collections": existing, "roles": roles}, ensure_ascii=False, indent=2), encoding="utf-8")
    for name, fields in COLLECTIONS.items():
        if not existing[name]:
            pb.request("POST", "/api/collections", {"name": name, "type": "base", "fields": fields, **RULES,
                       "indexes": [f"CREATE INDEX idx_{name}_created ON {name} (created)"]})
        else:
            absent = [item for item in fields if not any(current["name"] == item["name"] for current in existing[name]["fields"])]
            if absent or any(existing[name].get(key) is not None for key in RULES):
                pb.request("PATCH", f"/api/collections/{existing[name]['id']}", {"fields": [*existing[name]["fields"], *absent], **RULES})
    if missing_permissions:
        pb.request("PATCH", f"/api/collections/{pb.roles_collection}/records/{osi['id']}",
                   {"permisos": [*current_permissions, *missing_permissions]})
    if not options.sin_datos_iniciales:
        for name, items in validated.items():
            if counts[name] == 0:
                for item in items:
                    pb.request("POST", f"/api/collections/{name}/records", {**item, "created_by": SEED_ACTOR, "updated_by": SEED_ACTOR})
    for name in COLLECTIONS:
        verified = pb.collection(name)
        assert verified and all(verified.get(key) is None for key in RULES)
    updated_osi = next(role for role in pb.records(pb.roles_collection) if role.get("name") == OSI_ROLE)
    assert all(item in (updated_osi.get("permisos") or []) for item in NEW_OSI_PERMISSIONS)
    summary.update(aplicado=True, respaldo=str(backup))
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
