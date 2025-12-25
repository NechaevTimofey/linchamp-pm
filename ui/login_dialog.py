from PyQt5.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox,
)
from services.auth import AuthService


class LoginDialog(QDialog):
    """
    Диалог входа в менеджер паролей.
    """

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Вход")
        self._init_ui()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()

        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)

        button = QPushButton("Войти")
        button.clicked.connect(self._login)

        layout.addWidget(QLabel("Введите локальный пароль"))
        layout.addWidget(self.password_input)
        layout.addWidget(button)

        self.setLayout(layout)

    def _login(self) -> None:
        if AuthService.verify(self.password_input.text()):
            self.accept()
        else:
            QMessageBox.warning(self, "Ошибка", "Неверный пароль")
