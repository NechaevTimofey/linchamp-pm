from PyQt5.QtWidgets import QMainWindow, QTabWidget
from ui.password_tab import PasswordTab
from ui.settings_tab import SettingsTab


class MainWindow(QMainWindow):
    """
    Главное окно приложения.
    """

    def __init__(self):
        super().__init__()
        self.setWindowTitle("linchamp-PM")
        self.setFixedSize(500, 500)

        self.tabs = QTabWidget()
        self.tabs.addTab(PasswordTab(), "Менеджер паролей")
        self.tabs.addTab(SettingsTab(), "Настройки")

        self.setCentralWidget(self.tabs)
