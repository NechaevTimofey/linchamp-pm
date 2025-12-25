import hashlib


def hash_password(password: str) -> str:
    """
    Возвращает SHA-256 хэш пароля.
    """
    return hashlib.sha256(password.encode("utf-8")).hexdigest()
