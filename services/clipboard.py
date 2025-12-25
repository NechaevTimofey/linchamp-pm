from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QTimer
from models.entry import PasswordEntry


class ClipboardService:
    """
    Копирование данных с автоочисткой.
    """

    CLEAR_TIMEOUT_MS = 15_000  # 15 секунд

    @classmethod
    def copy(cls, entry: PasswordEntry) -> None:
        lines = [
            f"логин: {entry.login}",
            f"пароль: {entry.password}",
        ]

        if entry.email:
            lines.append(f"почта: {entry.email}")
        if entry.resource:
            lines.append(f"ресурс: {entry.resource}")
        if entry.notes:
            lines.append(f"заметки: {entry.notes}")

        QApplication.clipboard().setText("\n".join(lines))

        timer = QTimer()
        timer.setSingleShot(True)
        timer.timeout.connect(QApplication.clipboard().clear)
        timer.start(cls.CLEAR_TIMEOUT_MS)
