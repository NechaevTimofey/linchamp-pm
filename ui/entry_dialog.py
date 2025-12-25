from PyQt5.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QHBoxLayout,
    QMessageBox,
)
from models.entry import PasswordEntry
from services.validator import EntryValidator, ValidationError
from services.auth import AuthService
from ui.dialogs import PasswordConfirmDialog


class EntryDialog(QDialog):
    """
    Окно просмотра и редактирования записи.
    """

    def __init__(self, entry: PasswordEntry):
        super().__init__()
        self.entry = entry
        self.setWindowTitle("Запись")
        self._init_ui()
        self._load_data()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()

        self.login_input = QLineEdit()
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)

        self.email_input = QLineEdit()
        self.service_input = QLineEdit()
        self.notes_input = QLineEdit()

        toggle_btn = QPushButton("Показать пароль")
        toggle_btn.clicked.connect(self._toggle_password)

        save_btn = QPushButton("Сохранить")
        save_btn.clicked.connect(self._save)

        layout.addWidget(QLabel("Логин*"))
        layout.addWidget(self.login_input)

        layout.addWidget(QLabel("Пароль*"))
        layout.addWidget(self.password_input)
        layout.addWidget(toggle_btn)

        layout.addWidget(QLabel("Почта"))
        layout.addWidget(self.email_input)

        layout.addWidget(QLabel("Сервис"))
        layout.addWidget(self.service_input)

        layout.addWidget(QLabel("Примечание"))
        layout.addWidget(self.notes_input)

        layout.addWidget(save_btn)

        self.setLayout(layout)

    def _load_data(self) -> None:
        self.login_input.setText(self.entry.login)
        self.password_input.setText(self.entry.password)
        self.email_input.setText(self.entry.email or "")
        self.service_input.setText(self.entry.resource or "")
        self.notes_input.setText(self.entry.notes or "")

    def _toggle_password(self) -> None:
        mode = self.password_input.echoMode()
        self.password_input.setEchoMode(
            QLineEdit.Normal if mode == QLineEdit.Password else QLineEdit.Password
        )

    def _save(self) -> None:
        if AuthService.is_enabled():
            dialog = PasswordConfirmDialog()
            if dialog.exec_() != dialog.Accepted:
                return

        try:
            EntryValidator.validate_login(self.login_input.text())
            EntryValidator.validate_password(self.password_input.text())
        except ValidationError as exc:
            QMessageBox.warning(self, "Ошибка", str(exc))
            return

        self.entry.login = self.login_input.text()
        self.entry.password = self.password_input.text()
        self.entry.email = self.email_input.text() or None
        self.entry.resource = self.service_input.text() or None
        self.entry.notes = self.notes_input.text() or None

        self.accept()
