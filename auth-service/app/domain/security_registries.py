from datetime import date

RISK_COLLECTION = "risk_matrix_entry"
INCIDENT_COLLECTION = "incident_register_entry"
REGISTRY_COLLECTIONS = {RISK_COLLECTION, INCIDENT_COLLECTION}

TREATMENTS = ("Aceptar", "Reducir", "Evitar", "Compartir")
CONTROL_TYPES = ("P", "D", "C")
CONTROL_LEVELS = ("A", "S", "M")
CONTROL_FREQUENCIES = ("D", "S", "M", "A", "PT")
IMPACTS = ("Alto", "Medio", "Bajo")
URGENCIES = ("Alta", "Media", "Baja")

TYPOLOGIES = (
    "1. Pérdida de servicio",
    "2. Pérdida de equipo o instalaciones",
    "3. Sobrecargo o mal funcionamiento del sistema",
    "4. Errores humanos",
    "5. Incumplimiento de políticas o procedimientos",
    "6. Deficiencias de controles de seguridad física",
    "7. Cambios incontrolables en el sistema",
    "8. Mal funcionamiento del software",
    "9. Mal funcionamiento del hardware",
    "10. Código malicioso",
    "11. Denegación de servicio",
    "12. Errores resultantes de datos incompletos o no actualizados",
    "13. Violaciones en la confidencialidad e integridad de la información",
    "14. Mal uso de los sistemas de información",
    "15. Accesos no autorizados exitosos",
    "16. Intentos recurrentes y no recurrentes de acceso no autorizado",
    "17. Configuración débil en servidores",
    "18. Falla de componentes de Hw",
)

CRITICALITY_TABLE = {
    "Alto": {"Alta": "Crítico", "Media": "Crítico", "Baja": "Moderado"},
    "Medio": {"Alta": "Crítico", "Media": "Moderado", "Baja": "Leve"},
    "Bajo": {"Alta": "Moderado", "Media": "Leve", "Baja": "Leve"},
}


def risk_level(score: int) -> str:
    if score <= 4:
        return "Bajo"
    if score <= 9:
        return "Moderado"
    if score <= 16:
        return "Alto"
    return "Extremo"


def incident_criticality(impact: str, urgency: str) -> str:
    return CRITICALITY_TABLE.get(impact, {}).get(urgency, "Leve")


def is_iso_date(value: str) -> bool:
    try:
        date.fromisoformat(value[:10])
    except ValueError:
        return False
    return len(value) >= 10


def risk_view(record: dict) -> dict:
    probability = int(record.get("probability") or 1)
    impact = int(record.get("impact") or 1)
    residual_probability = int(record.get("residual_probability") or 1)
    residual_impact = int(record.get("residual_impact") or 1)
    inherent = probability * impact
    residual = residual_probability * residual_impact
    return {
        "id": str(record.get("id") or ""),
        "asset": record.get("asset", ""),
        "threat": record.get("threat", ""),
        "consequence": record.get("consequence", ""),
        "probability": probability,
        "impact": impact,
        "inherent_score": inherent,
        "inherent_level": risk_level(inherent),
        "treatment": record.get("treatment", ""),
        "controls": record.get("controls", ""),
        "control_type": record.get("control_type", ""),
        "control_level": record.get("control_level", ""),
        "control_frequency": record.get("control_frequency", ""),
        "residual_probability": residual_probability,
        "residual_impact": residual_impact,
        "residual_score": residual,
        "residual_level": risk_level(residual),
        "created_by": record.get("created_by", ""),
        "updated_by": record.get("updated_by", ""),
        "created": record.get("created", ""),
        "updated": record.get("updated", ""),
    }


def incident_view(record: dict) -> dict:
    impact = record.get("impact", "")
    urgency = record.get("urgency", "")
    return {
        "id": str(record.get("id") or ""),
        "description": record.get("description", ""),
        "occurred_at": record.get("occurred_at", ""),
        "resolved_at": record.get("resolved_at", ""),
        "affected_assets": record.get("affected_assets", ""),
        "typology": record.get("typology", ""),
        "threat": record.get("threat", ""),
        "impact": impact,
        "urgency": urgency,
        "criticality": incident_criticality(impact, urgency),
        "solution_applied": record.get("solution_applied", ""),
        "created_by": record.get("created_by", ""),
        "updated_by": record.get("updated_by", ""),
        "created": record.get("created", ""),
        "updated": record.get("updated", ""),
    }
