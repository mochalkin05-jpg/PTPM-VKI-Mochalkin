"""Проверка email из lab1-logging/main.py для формы регистрации."""
import re


_LOCAL = r"[a-zA-Z0-9_+-]+(?:\.[a-zA-Z0-9_+-]+)*"
_LABEL = r"[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?"
_EMAIL = re.compile(rf"{_LOCAL}@{_LABEL}(?:\.{_LABEL})+")


def is_valid_email(login: str) -> bool:
    """Проверяет учебную ASCII-маску адреса с составным доменом."""
    return isinstance(login, str) and _EMAIL.fullmatch(login) is not None
