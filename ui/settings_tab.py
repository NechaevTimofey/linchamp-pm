from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox,
    QCheckBox,
)
from config.env_manager import EnvManager
from security.hashing import hash_password


class SettingsTab(QWidget):
    """
    Настройки локального пароля.
    """

    def __init__(self):
        super().__init__()
        self._init_ui()
        self._load_settings()
        self._toggle_password_fields()

    def _init_ui(self) -> None:
        layout = QVBoxLayout()

        self.enable_checkbox = QCheckBox("Включить локальный пароль")
        self.enable_checkbox.setChecked(EnvManager.is_enabled())
        self.enable_checkbox.stateChanged.connect(self._toggle_password_fields)

        self.password_label = QLabel("Пароль")
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)

        self.save_password_btn = QPushButton("Сохранить")
        self.save_password_btn.clicked.connect(self._save)

        layout.addWidget(self.enable_checkbox)
        layout.addWidget(self.password_label)
        layout.addWidget(self.password_input)
        layout.addWidget(self.save_password_btn)
        layout.addStretch()

        self.setLayout(layout)

    def _load_settings(self) -> None:
        # Если нужно, чтобы пароль поле было пустым при загрузке настроек
        self.password_input.clear()

    def _save(self) -> None:
        if not self.enable_checkbox.isChecked():
            EnvManager.disable_password()
            QMessageBox.information(self, "OK", "Локальный пароль отключён")
            self._toggle_password_fields()
            return

        password = self.password_input.text()
        if len(password) < 4:
            QMessageBox.warning(self, "Ошибка", "Минимум 4 символа")
            return

        EnvManager.set_password(hash_password(password))
        QMessageBox.information(self, "OK", "Локальный пароль включён")

    def _toggle_password_fields(self) -> None:
        enabled = self.enable_checkbox.isChecked()

        self.password_label.setVisible(enabled)
        self.password_input.setVisible(enabled)
