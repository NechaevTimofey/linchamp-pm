import json
from pathlib import Path
from models.folder import Folder
from models.entry import PasswordEntry
from security.crypto import CryptoService
from services.auth import AuthService


DATA_FILE = Path("vault.dat")


class SecureStorage:
    """
    Зашифрованное хранилище данных.
    """

    @staticmethod
    def save(folders: list[Folder], master_password: str) -> None:
        raw = []

        for folder in folders:
            raw.append({
                "name": folder.name,
                "entries": [e.__dict__ for e in folder.entries],
            })

        json_data = json.dumps(raw, ensure_ascii=False).encode("utf-8")
        encrypted = CryptoService.encrypt(json_data, master_password)
        DATA_FILE.write_bytes(encrypted)

    @staticmethod
    def load(master_password: str) -> list[Folder]:
        if not DATA_FILE.exists():
            return []

        encrypted = DATA_FILE.read_bytes()
        decrypted = CryptoService.decrypt(encrypted, master_password)
        raw = json.loads(decrypted.decode("utf-8"))

        folders: list[Folder] = []
        for f in raw:
            folder = Folder(f["name"])
            for e in f["entries"]:
                folder.add_entry(PasswordEntry(**e))
            folders.append(folder)

        return folders
