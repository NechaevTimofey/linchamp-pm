from dataclasses import dataclass
from typing import Optional


@dataclass
class PasswordEntry:
    """
    Модель записи пароля.
    """
    login: str
    password: str
    email: Optional[str] = None
    resource: Optional[str] = None
    notes: Optional[str] = None
