from config.env_manager import EnvManager
from security.hashing import hash_password


class AuthService:
    """
    Проверка и состояние локального пароля.
    """

    @staticmethod
    def is_enabled() -> bool:
        return EnvManager.is_enabled()

    @staticmethod
    def verify(password: str) -> bool:
        if not EnvManager.is_enabled():
            return True

        stored = EnvManager.get_password_hash()
        return stored == hash_password(password)
