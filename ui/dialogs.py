from PyQt5.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox,
)
from services.auth import AuthService


class PasswordConfirmDialog(QDialog):
    """
    Диалог подтверждения локального пароля.

    Используется перед изменением или удалением данных.
    """

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Подтверждение пароля")
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()

        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)

        confirm_button = QPushButton("Подтвердить")
        confirm_button.clicked.connect(self._on_confirm)

        layout.addWidget(QLabel("Введите локальный пароль"))
        layout.addWidget(self.password_input)
        layout.addWidget(confirm_button)

        self.setLayout(layout)

    def _on_confirm(self) -> None:
        if AuthService.verify(self.password_input.text()):
            self.accept()
        else:
            QMessageBox.warning(self, "Ошибка", "Неверный пароль")
