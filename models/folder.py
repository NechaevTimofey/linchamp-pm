from typing import List
from models.entry import PasswordEntry


class Folder:
    """
    Папка, содержащая записи.
    """

    def __init__(self, name: str):
        self.name = name
        self.entries: List[PasswordEntry] = []

    def add_entry(self, entry: PasswordEntry) -> None:
        self.entries.append(entry)

    def remove_entry(self, entry: PasswordEntry) -> None:
        self.entries.remove(entry)
