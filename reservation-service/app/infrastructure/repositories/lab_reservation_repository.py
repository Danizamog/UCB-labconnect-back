import asyncio
import logging
from datetime import date, timedelta

import httpx

from app.core.config import settings
from app.core.datetime_utils import parse_datetime
from app.infrastructure.pocketbase_base import PocketBaseClient
from app.schemas.lab_reservation import RESERVATION_STATUSES, LabReservationCreate, LabReservationResponse, LabReservationUpdate

_COLLECTION = settings.pb_lab_reservation_collection
logger = logging.getLogger(__name__)


def _day_range_clause(field: str, day: str) -> str:
    """Filtro PocketBase para 'todo el dia X' sobre un campo datetime.

    Usa rango lexicografico (>= dia AND < dia siguiente) en vez del operador
    LIKE (~) para que PocketBase pueda usar indices sobre el campo.
    """
    normalized = str(day or "").strip()
    if not normalized:
        return ""
    try:
        current = date.fromisoformat(normalized)
    except ValueError:
        return f'{field}~"{_escape_filter_value(normalized)}"'
    next_day = (current + timedelta(days=1)).isoformat()
    return f'{field}>="{_escape_filter_value(normalized)}" && {field}<"{_escape_filter_value(next_day)}"'


def _to_response(record: dict) -> LabReservationResponse:
    return LabReservationResponse(
        id=record.get("id", ""),
        laboratory_id=record.get("laboratory_id", ""),
        area_id=record.get("area_id", ""),
        requested_by=record.get("requested_by", ""),
        purpose=record.get("purpose", ""),
        start_at=record.get("start_at", ""),
        end_at=record.get("end_at", ""),
        status=record.get("status", "pending"),
        attendees_count=record.get("attendees_count"),
        notes=record.get("notes", ""),
        approved_by=record.get("approved_by", ""),
        approved_at=record.get("approved_at", ""),
        cancel_reason=record.get("cancel_reason", ""),
        is_active=bool(record.get("is_active", True)),
        created=record.get("created", ""),
        updated=record.get("updated", ""),
        requested_by_name=record.get("requested_by_name", ""),
        requested_by_email=record.get("requested_by_email", ""),
        station_label=record.get("station_label", ""),
        check_in_at=record.get("check_in_at", ""),
        check_out_at=record.get("check_out_at", ""),
        is_walk_in=bool(record.get("is_walk_in", False)),
        user_modification_count=int(record.get("user_modification_count") or 0),
        # Registros verdaderamente legacy sin el campo se tratan como exclusivos para no
        # perder el bloqueo previo. Los registros ya migrados traen el valor explicito.
        requires_full_lab=bool(record.get("requires_full_lab", True)),
        responsible_teacher=record.get("responsible_teacher", "") or "",
        responsible_teacher_name=record.get("responsible_teacher_name", "") or "",
        project_description=record.get("project_description", "") or "",
    )


def _has_overlap(start_a: str, end_a: str, start_b: str, end_b: str) -> bool:
    a_start = parse_datetime(start_a)
    a_end = parse_datetime(end_a)
    b_start = parse_datetime(start_b)
    b_end = parse_datetime(end_b)
    return a_start < b_end and b_start < a_end


def _escape_filter_value(value: str) -> str:
    return str(value).replace("\\", "\\\\").replace('"', '\\"')


class LabReservationRepository:
    def __init__(self, client: PocketBaseClient) -> None:
        self._client = client
        self._base = f"/api/collections/{_COLLECTION}/records"

    async def record_application_event(self, action: str, reservation: LabReservationResponse, actor: dict) -> None:
        payload = {
            "action": action,
            "actor_id": str(actor.get("user_id") or ""),
            "actor_email": str(actor.get("email") or ""),
            "target_type": "laboratory_reservation",
            "target_id": reservation.id,
            "result": "success",
            "metadata": {"laboratory_id": reservation.laboratory_id, "status": reservation.status},
        }
        try:
            await self._client.arequest("POST", "/api/collections/security_audit_event/records", payload=payload)
        except (httpx.HTTPError, ValueError, RuntimeError):
            logger.warning("No se pudo guardar el evento %s para la reserva %s", action, reservation.id)

    def list_for_laboratory_day(self, laboratory_id: str, day: str, per_page: int = 200) -> list[LabReservationResponse]:
        normalized_laboratory_id = str(laboratory_id or "").strip()
        normalized_day = str(day or "").strip()
        if not normalized_laboratory_id or not normalized_day:
            return []

        items: list[LabReservationResponse] = []
        current_page = 1
        filter_expression = (
            f'laboratory_id="{_escape_filter_value(normalized_laboratory_id)}" '
            f'&& {_day_range_clause("start_at", normalized_day)}'
        )

        while True:
            data = self._client.request(
                "GET",
                self._base,
                params={
                    "page": current_page,
                    "perPage": per_page,
                    "sort": "start_at",
                    "filter": filter_expression,
                },
            )
            if not isinstance(data, dict):
                break
            records = data.get("items", [])
            if not isinstance(records, list) or not records:
                break
            items.extend(_to_response(r) for r in records if isinstance(r, dict))
            total_pages = int(data.get("totalPages", current_page))
            if current_page >= total_pages:
                break
            current_page += 1

        return items

    def list_all(self, page: int = 1, per_page: int = 200) -> list[LabReservationResponse]:
        items: list[LabReservationResponse] = []
        current_page = page

        while True:
            data = self._client.request(
                "GET",
                self._base,
                params={"page": current_page, "perPage": per_page, "sort": "start_at"},
            )
            if not isinstance(data, dict):
                break
            records = data.get("items", [])
            if not isinstance(records, list) or not records:
                break
            items.extend(_to_response(r) for r in records if isinstance(r, dict))
            total_pages = int(data.get("totalPages", current_page))
            if current_page >= total_pages:
                break
            current_page += 1

        return items

    def list_in_window_by_statuses(
        self,
        *,
        statuses: list[str],
        start_from: str,
        end_to: str,
        per_page: int = 200,
    ) -> list[LabReservationResponse]:
        normalized_statuses = [str(s).strip() for s in statuses if str(s or "").strip()]
        if not normalized_statuses:
            return []

        status_clause = "(" + " || ".join(
            f'status="{_escape_filter_value(s)}"' for s in normalized_statuses
        ) + ")"
        clauses = [
            status_clause,
            'is_active=true',
            f'end_at>="{_escape_filter_value(start_from)}"',
            f'start_at<="{_escape_filter_value(end_to)}"',
        ]
        filter_expression = " && ".join(clauses)

        items: list[LabReservationResponse] = []
        current_page = 1
        while True:
            data = self._client.request(
                "GET",
                self._base,
                params={
                    "page": current_page,
                    "perPage": per_page,
                    "sort": "start_at",
                    "filter": filter_expression,
                },
            )
            if not isinstance(data, dict):
                break
            records = data.get("items", [])
            if not isinstance(records, list) or not records:
                break
            items.extend(_to_response(r) for r in records if isinstance(r, dict))
            total_pages = int(data.get("totalPages", current_page))
            if current_page >= total_pages:
                break
            current_page += 1
        return items

    def list_upcoming_for_user(
        self,
        user_id: str,
        *,
        now_iso: str,
        limit: int | None = None,
        per_page: int = 200,
    ) -> list[LabReservationResponse]:
        """Lista solo reservas vigentes (end_at >= now y no en estado final).

        Filtra directamente en PocketBase para evitar traer todo el historial
        del usuario. Si se pasa `limit`, corta tan pronto se alcanza para no
        paginar de mas.
        """
        normalized_user = str(user_id or "").strip()
        if not normalized_user:
            return []

        clauses = [
            f'requested_by="{_escape_filter_value(normalized_user)}"',
            f'end_at>="{_escape_filter_value(now_iso)}"',
            'status!="rejected"',
            'status!="cancelled"',
            'status!="completed"',
            'status!="absent"',
        ]
        filter_expression = " && ".join(clauses)

        page_size = per_page
        if limit is not None and limit > 0:
            page_size = min(per_page, limit)

        items: list[LabReservationResponse] = []
        current_page = 1
        while True:
            data = self._client.request(
                "GET",
                self._base,
                params={
                    "page": current_page,
                    "perPage": page_size,
                    "sort": "start_at",
                    "filter": filter_expression,
                },
            )
            if not isinstance(data, dict):
                break
            records = data.get("items", [])
            if not isinstance(records, list) or not records:
                break
            items.extend(_to_response(r) for r in records if isinstance(r, dict))
            if limit is not None and len(items) >= limit:
                return items[:limit]
            total_pages = int(data.get("totalPages", current_page))
            if current_page >= total_pages:
                break
            current_page += 1
        return items

    def list_active_approved_with_start_before(
        self,
        *,
        start_before: str,
        start_after: str | None = None,
        page: int = 1,
        per_page: int = 200,
    ) -> list[LabReservationResponse]:
        items: list[LabReservationResponse] = []
        current_page = page

        clauses = [
            'status="approved"',
            'is_active=true',
            f'start_at<="{_escape_filter_value(start_before)}"',
        ]
        if start_after:
            clauses.append(f'start_at>"{_escape_filter_value(start_after)}"')
        filter_expression = " && ".join(clauses)

        while True:
            data = self._client.request(
                "GET",
                self._base,
                params={
                    "page": current_page,
                    "perPage": per_page,
                    "sort": "start_at",
                    "filter": filter_expression,
                },
            )
            if not isinstance(data, dict):
                break
            records = data.get("items", [])
            if not isinstance(records, list) or not records:
                break
            items.extend(_to_response(r) for r in records if isinstance(r, dict))
            total_pages = int(data.get("totalPages", current_page))
            if current_page >= total_pages:
                break
            current_page += 1

        return items

    def _build_filter_expression(
        self,
        *,
        laboratory_id: str | None = None,
        day: str | None = None,
        status_filter: str | None = None,
        requested_by: str | None = None,
    ) -> str | None:
        clauses: list[str] = []
        if laboratory_id:
            clauses.append(f'laboratory_id="{_escape_filter_value(str(laboratory_id).strip())}"')
        if status_filter:
            clauses.append(f'status="{_escape_filter_value(str(status_filter).strip())}"')
        if requested_by:
            clauses.append(f'requested_by="{_escape_filter_value(str(requested_by).strip())}"')
        if day:
            day_clause = _day_range_clause("start_at", str(day).strip())
            if day_clause:
                clauses.append(day_clause)

        return " && ".join(clauses) if clauses else None

    @staticmethod
    def _build_sort_expression(sort_by: str, sort_type: str) -> str:
        normalized_sort_by = "start_at" if sort_by == "date" else str(sort_by or "start_at").strip()
        normalized_sort_type = str(sort_type or "ASC").strip().upper()
        return f"-{normalized_sort_by}" if normalized_sort_type == "DESC" else normalized_sort_by

    def list_filtered(
        self,
        *,
        laboratory_id: str | None = None,
        day: str | None = None,
        status_filter: str | None = None,
        requested_by: str | None = None,
        sort_by: str = "start_at",
        sort_type: str = "ASC",
        per_page: int = 200,
    ) -> list[LabReservationResponse]:
        items: list[LabReservationResponse] = []
        current_page = 1
        filter_expression = self._build_filter_expression(
            laboratory_id=laboratory_id,
            day=day,
            status_filter=status_filter,
            requested_by=requested_by,
        )
        sort_expression = self._build_sort_expression(sort_by, sort_type)

        while True:
            data = self._client.request(
                "GET",
                self._base,
                params={
                    "page": current_page,
                    "perPage": per_page,
                    "sort": sort_expression,
                    **({"filter": filter_expression} if filter_expression else {}),
                },
            )
            if not isinstance(data, dict):
                break
            records = data.get("items", [])
            if not isinstance(records, list) or not records:
                break
            items.extend(_to_response(r) for r in records if isinstance(r, dict))
            total_pages = int(data.get("totalPages", current_page))
            if current_page >= total_pages:
                break
            current_page += 1

        return items

    def search_page(
        self,
        *,
        laboratory_id: str | None = None,
        day: str | None = None,
        status_filter: str | None = None,
        requested_by: str | None = None,
        page_number: int = 0,
        page_size: int = 10,
        sort_by: str = "start_at",
        sort_type: str = "DESC",
    ) -> tuple[list[LabReservationResponse], int]:
        filter_expression = self._build_filter_expression(
            laboratory_id=laboratory_id,
            day=day,
            status_filter=status_filter,
            requested_by=requested_by,
        )
        sort_expression = self._build_sort_expression(sort_by, sort_type)
        data = self._client.request(
            "GET",
            self._base,
            params={
                "page": page_number + 1,
                "perPage": page_size,
                "sort": sort_expression,
                **({"filter": filter_expression} if filter_expression else {}),
            },
        )
        if not isinstance(data, dict):
            return [], 0

        records = data.get("items", [])
        total_items = int(data.get("totalItems", 0) or 0)
        if not isinstance(records, list):
            return [], total_items
        return [_to_response(record) for record in records if isinstance(record, dict)], total_items

    def get_by_id(self, reservation_id: str) -> LabReservationResponse | None:
        try:
            data = self._client.request("GET", f"{self._base}/{reservation_id}")
        except httpx.HTTPStatusError as exc:
            if exc.response.status_code == 404:
                return None
            raise
        if not isinstance(data, dict):
            return None
        return _to_response(data)

    def create(self, body: LabReservationCreate, current_user: dict | None = None) -> LabReservationResponse:
        start_at = parse_datetime(body.start_at)
        end_at = parse_datetime(body.end_at)
        if end_at <= start_at:
            raise ValueError("end_at debe ser mayor a start_at")

        payload = body.model_dump()
        payload["status"] = "pending"

        payload["is_active"] = True if payload.get("is_active") is None else bool(payload.get("is_active"))
        payload["user_modification_count"] = int(payload.get("user_modification_count") or 0)
        # Default: compartida (varias reservas pueden coexistir en el mismo horario).
        payload["requires_full_lab"] = bool(payload.get("requires_full_lab"))
        # Campos opcionales de docente responsable / descripcion del proyecto: PocketBase
        # espera cadenas (relacion vacia = "") en vez de None.
        payload["responsible_teacher"] = str(payload.get("responsible_teacher") or "")
        payload["responsible_teacher_name"] = str(payload.get("responsible_teacher_name") or "")
        payload["project_description"] = str(payload.get("project_description") or "")
        payload["requested_by"] = payload.get("requested_by") or (current_user or {}).get("user_id") or ""
        if current_user:
            payload["requested_by_name"] = str(current_user.get("name") or current_user.get("username") or "").strip()
            payload["requested_by_email"] = str(current_user.get("email") or "").strip()
        if not payload["requested_by"]:
            raise ValueError("requested_by es requerido")

        # La validacion de overlap la hace el endpoint dentro del laboratory lock
        # (ver _validate_reservation_time_rules en api/v1/endpoints/reservations.py)
        # antes de invocar este metodo, asi que aqui no se repite la query.

        try:
            data = self._client.request("POST", self._base, payload=payload)
        except Exception as exc:
            logger.warning("No se pudo guardar la reserva en PocketBase: %s", type(exc).__name__)
            raise RuntimeError("No se pudo guardar la reserva") from exc
        
        if not isinstance(data, dict):
            logger.warning("PocketBase devolvio una respuesta invalida al crear una reserva")
            raise RuntimeError("No se pudo guardar la reserva")
        return _to_response(data)

    def update(self, reservation_id: str, body: LabReservationUpdate) -> LabReservationResponse | None:
        existing = self.get_by_id(reservation_id)
        if existing is None:
            return None

        payload = {k: v for k, v in body.model_dump().items() if v is not None}

        next_start = payload.get("start_at", existing.start_at)
        next_end = payload.get("end_at", existing.end_at)
        next_laboratory = payload.get("laboratory_id", existing.laboratory_id)

        if parse_datetime(next_end) <= parse_datetime(next_start):
            raise ValueError("end_at debe ser mayor a start_at")

        if "status" in payload and payload["status"] not in RESERVATION_STATUSES:
            raise ValueError(f"status invalido: {payload['status']}")

        # La validacion de overlap la hace el endpoint dentro del laboratory lock
        # antes de invocar este metodo.

        data = self._client.request("PATCH", f"{self._base}/{reservation_id}", payload=payload)
        if not isinstance(data, dict):
            raise ValueError("PocketBase devolvio una respuesta invalida al actualizar reserva")
        return _to_response(data)

    def delete(self, reservation_id: str) -> bool:
        # DESHABILITADO: Las reservas nunca deben ser borradas
        # Solo deben cambiar de status a 'cancelled' para mantener historial
        raise NotImplementedError(
            "No se pueden borrar reservas. Use update() con status='cancelled' en lugar de delete()."
        )

    async def alist_filtered(self, **kwargs) -> list[LabReservationResponse]:
        return await asyncio.to_thread(self.list_filtered, **kwargs)

    async def alist_for_laboratory_day(self, laboratory_id: str, day: str, per_page: int = 200) -> list[LabReservationResponse]:
        return await asyncio.to_thread(self.list_for_laboratory_day, laboratory_id, day, per_page)

    async def asearch_page(self, **kwargs) -> tuple[list[LabReservationResponse], int]:
        return await asyncio.to_thread(self.search_page, **kwargs)

    async def aget_by_id(self, reservation_id: str) -> LabReservationResponse | None:
        return await asyncio.to_thread(self.get_by_id, reservation_id)

    async def acreate(self, body: LabReservationCreate, current_user: dict | None = None) -> LabReservationResponse:
        return await asyncio.to_thread(self.create, body, current_user)

    async def aupdate(self, reservation_id: str, body: LabReservationUpdate) -> LabReservationResponse | None:
        return await asyncio.to_thread(self.update, reservation_id, body)
