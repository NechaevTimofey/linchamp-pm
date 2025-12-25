import json
from pathlib import Path
from models.folder import Folder
from models.entry import PasswordEntry


DATA_FILE = Path("data.json")


class JsonStorage:
    """
    Временное хранилище данных (будет заменено на зашифрованное).
    """

    @staticmethod
    def save(folders: list[Folder]) -> None:
        data = []

        for folder in folders:
            data.append({
                "name": folder.name,
                "entries": [
                    {
                        "login": e.login,
                        "password": e.password,
                        "email": e.email,
                        "resource": e.resource,
                        "notes": e.notes,
                    }
                    for e in folder.entries
                ],
            })

        DATA_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2))

    @staticmethod
    def load() -> list[Folder]:
        if not DATA_FILE.exists():
            return []

        raw = json.loads(DATA_FILE.read_text())
        folders: list[Folder] = []

        for f in raw:
            folder = Folder(f["name"])
            for e in f["entries"]:
                folder.add_entry(PasswordEntry(**e))
            folders.append(folder)

        return folders
