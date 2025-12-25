import re


class ValidationError(Exception):
    pass


class EntryValidator:
    """
    Валидация полей записи.
    """

    _cyrillic = re.compile(r"[А-Яа-яЁё]")

    @staticmethod
    def validate_login(login: str) -> None:
        if not login.strip():
            raise ValidationError("Логин обязателен")

    @classmethod
    def validate_password(cls, password: str) -> None:
        if not 4 <= len(password) <= 64:
            raise ValidationError("Пароль: 4–64 символа")

        if cls._cyrillic.search(password):
            raise ValidationError("Пароль не должен содержать кириллицу")
