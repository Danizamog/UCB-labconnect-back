from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator

from app.domain.security_registries import TYPOLOGIES, is_iso_date

Score = Field(ge=1, le=5)


class RiskEntryIn(BaseModel):
    asset: str = Field(min_length=2, max_length=160)
    threat: str = Field(min_length=2, max_length=300)
    consequence: str = Field(min_length=2, max_length=400)
    probability: int = Score
    impact: int = Score
    treatment: Literal["Aceptar", "Reducir", "Evitar", "Compartir"] = "Reducir"
    controls: str = Field(default="", max_length=800)
    control_type: Literal["P", "D", "C"] = "P"
    control_level: Literal["A", "S", "M"] = "A"
    control_frequency: Literal["D", "S", "M", "A", "PT"] = "PT"
    residual_probability: int = Score
    residual_impact: int = Score

    @field_validator("asset", "threat", "consequence", "controls")
    @classmethod
    def strip_text(cls, value: str) -> str:
        return value.strip()


class RiskEntryOut(BaseModel):
    id: str
    asset: str
    threat: str
    consequence: str
    probability: int
    impact: int
    inherent_score: int
    inherent_level: str
    treatment: str
    controls: str
    control_type: str
    control_level: str
    control_frequency: str
    residual_probability: int
    residual_impact: int
    residual_score: int
    residual_level: str
    created_by: str
    updated_by: str
    created: str
    updated: str


class IncidentEntryIn(BaseModel):
    description: str = Field(min_length=3, max_length=600)
    occurred_at: str = Field(min_length=10, max_length=40)
    resolved_at: str = Field(default="", max_length=40)
    affected_assets: str = Field(min_length=2, max_length=300)
    typology: str = Field(min_length=2, max_length=160)
    threat: str = Field(min_length=2, max_length=300)
    impact: Literal["Alto", "Medio", "Bajo"]
    urgency: Literal["Alta", "Media", "Baja"]
    solution_applied: str = Field(default="", max_length=800)

    @field_validator("description", "affected_assets", "threat", "solution_applied")
    @classmethod
    def strip_text(cls, value: str) -> str:
        return value.strip()

    @field_validator("typology")
    @classmethod
    def known_typology(cls, value: str) -> str:
        if value not in TYPOLOGIES:
            raise ValueError("Tipologia no reconocida")
        return value

    @field_validator("occurred_at")
    @classmethod
    def valid_occurrence(cls, value: str) -> str:
        if not is_iso_date(value):
            raise ValueError("Fecha de ocurrencia invalida")
        return value

    @field_validator("resolved_at")
    @classmethod
    def valid_resolution(cls, value: str) -> str:
        if value and not is_iso_date(value):
            raise ValueError("Fecha de solucion invalida")
        return value

    @model_validator(mode="after")
    def resolution_after_occurrence(self) -> "IncidentEntryIn":
        if self.resolved_at and self.resolved_at[:10] < self.occurred_at[:10]:
            raise ValueError("La fecha de solucion no puede ser anterior a la ocurrencia")
        return self


class IncidentEntryOut(BaseModel):
    id: str
    description: str
    occurred_at: str
    resolved_at: str
    affected_assets: str
    typology: str
    threat: str
    impact: str
    urgency: str
    criticality: str
    solution_applied: str
    created_by: str
    updated_by: str
    created: str
    updated: str
