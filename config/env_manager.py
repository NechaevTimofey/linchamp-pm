from pathlib import Path

ENV_FILE = Path(".env")


class EnvManager:
    """
    Управление локальным паролем и его состоянием.
    """

    @staticmethod
    def set_password(password_hash: str) -> None:
        ENV_FILE.write_text(
            f"MASTER_PASSWORD={password_hash}\n"
            f"MASTER_PASSWORD_ENABLED=true"
        )

    @staticmethod
    def disable_password() -> None:
        ENV_FILE.write_text("MASTER_PASSWORD_ENABLED=false")

    @staticmethod
    def is_enabled() -> bool:
        if not ENV_FILE.exists():
            return False

        for line in ENV_FILE.read_text().splitlines():
            if line.startswith("MASTER_PASSWORD_ENABLED"):
                return line.split("=")[1].lower() == "true"
        return False

    @staticmethod
    def get_password_hash() -> str | None:
        if not ENV_FILE.exists():
            return None

        for line in ENV_FILE.read_text().splitlines():
            if line.startswith("MASTER_PASSWORD="):
                return line.split("=", 1)[1]
        return None
