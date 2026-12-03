import secrets
from datetime import datetime, timezone

from app.core.config import settings
from app.domain.entities.user import User
from app.domain.institutional_email import EXTERNAL_EMAIL_PATTERN, local_part_candidates
from app.domain.password_policy import password_expires_at, validate_password
from app.domain.repositories.user_repository import UserRepository
from app.infrastructure.security.password import hash_password

SECOND_SURNAME_REQUIRED_MESSAGE = (
    "Ya existe un correo con tu nombre y apellido. Ingresa tu segundo apellido para generar uno distinto."
)
NO_AVAILABLE_EMAIL_MESSAGE = "No pudimos generar un correo institucional disponible. Contacta a soporte."
EXTERNAL_EMAIL_INVALID_MESSAGE = "Ingresa un correo válido para tu cuenta externa"
EXTERNAL_EMAIL_INSTITUTIONAL_MESSAGE = "Los correos institucionales se generan automáticamente. Elige el tipo Estudiante o Docente."
EXISTING_ACCOUNT_MESSAGE = "Ya existe una cuenta con este correo. Inicia sesion."


def _is_institutional_email(email: str) -> bool:
    return email.count("@") == 1 and email.endswith(settings.institutional_email_domain)


class RegisterAccount:
    def __init__(self, repository: UserRepository) -> None:
        self.repository = repository

    def execute(
        self,
        *,
        user_type: str,
        first_name: str,
        last_name: str,
        second_last_name: str,
        email: str | None,
        password: str,
    ) -> str:
        validate_password(password)
        account_email = self._resolve_email(user_type, first_name, last_name, second_last_name, email)
        if self.repository.get_by_username(account_email) is not None:
            raise ValueError(EXISTING_ACCOUNT_MESSAGE)

        full_name = f"{first_name.strip()} {last_name.strip()}".strip()
        if second_last_name.strip():
            full_name = f"{full_name} {second_last_name.strip()}"
        changed_at = datetime.now(timezone.utc)
        created = self.repository.save_with_password(
            User(
                username=account_email,
                name=full_name,
                role=settings.registration_role_name,
                profile_type="guest",
                auth_provider="local",
                is_active=True,
                user_code=f"UCB-{changed_at.year}-{secrets.token_hex(4).upper()}",
                password_changed_at=changed_at.isoformat(),
                password_expires_at=password_expires_at(changed_at),
            ),
            password,
        )
        self.repository.record_password_hash(created.id or "", hash_password(password), "registration")
        return account_email

    def _resolve_email(
        self,
        user_type: str,
        first_name: str,
        last_name: str,
        second_last_name: str,
        email: str | None,
    ) -> str:
        if user_type == "externo":
            return self._external_email(email)

        candidates = local_part_candidates(user_type, first_name, last_name, second_last_name)
        for local_part in candidates:
            account_email = f"{local_part}{settings.institutional_email_domain}"
            if self.repository.get_by_username(account_email) is None:
                return account_email
        if len(candidates) == 1:
            raise ValueError(SECOND_SURNAME_REQUIRED_MESSAGE)
        raise ValueError(NO_AVAILABLE_EMAIL_MESSAGE)

    def _external_email(self, email: str | None) -> str:
        normalized = (email or "").strip().lower()
        if not EXTERNAL_EMAIL_PATTERN.match(normalized) or len(normalized) > 254:
            raise ValueError(EXTERNAL_EMAIL_INVALID_MESSAGE)
        if _is_institutional_email(normalized):
            raise ValueError(EXTERNAL_EMAIL_INSTITUTIONAL_MESSAGE)
        return normalized
