import secrets
from datetime import datetime, timezone

from app.core.config import settings
from app.domain.entities.user import User
from app.domain.password_policy import password_expires_at, validate_password
from app.domain.repositories.user_repository import UserRepository
from app.infrastructure.security.password import hash_password

EXTERNAL_EMAIL_PATTERN_MESSAGE = "Ingresa un correo valido para tu cuenta"
INSTITUTIONAL_EMAIL_MESSAGE = (
    "Los correos institucionales ingresan con Google institucional. El registro es solo para personas externas."
)
EXISTING_ACCOUNT_MESSAGE = "Ya existe una cuenta con este correo. Inicia sesion."
MAX_EMAIL_LENGTH = 254


def _is_valid_email(email: str) -> bool:
    if len(email) > MAX_EMAIL_LENGTH or email.count("@") != 1:
        return False
    local, domain = email.split("@")
    return bool(local) and "." in domain and not domain.startswith(".") and not domain.endswith(".") and " " not in email


def _is_institutional_email(email: str) -> bool:
    return email.endswith(settings.institutional_email_domain)


class RegisterAccount:
    def __init__(self, repository: UserRepository) -> None:
        self.repository = repository

    def execute(self, *, first_name: str, last_name: str, email: str, password: str) -> str:
        validate_password(password)
        account_email = email.strip().lower()
        if not _is_valid_email(account_email):
            raise ValueError(EXTERNAL_EMAIL_PATTERN_MESSAGE)
        if _is_institutional_email(account_email):
            raise ValueError(INSTITUTIONAL_EMAIL_MESSAGE)
        if self.repository.get_by_username(account_email) is not None:
            raise ValueError(EXISTING_ACCOUNT_MESSAGE)

        changed_at = datetime.now(timezone.utc)
        created = self.repository.save_with_password(
            User(
                username=account_email,
                name=f"{first_name.strip()} {last_name.strip()}".strip(),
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
