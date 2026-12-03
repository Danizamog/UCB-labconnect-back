import re
import unicodedata

USER_TYPES = ("estudiante", "docente", "externo")
EXTERNAL_EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def normalize_token(value: str) -> str:
    decomposed = unicodedata.normalize("NFKD", value)
    ascii_only = decomposed.encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]", "", ascii_only.lower())


def local_part_candidates(user_type: str, first_name: str, last_name: str, second_last_name: str) -> list[str]:
    first_token = normalize_token(first_name.split()[0]) if first_name.split() else ""
    last_token = normalize_token(last_name)
    second_initial = normalize_token(second_last_name)[:1]
    if not first_token or not last_token:
        raise ValueError("Tu nombre o apellido no permiten generar un correo institucional")

    if user_type == "estudiante":
        base = f"{first_token}.{last_token}"
    else:
        base = f"{first_token[0]}{last_token}"

    candidates = [base]
    if second_initial:
        candidates.append(f"{base}{second_initial}")
    return candidates
