import sys
from PyQt5.QtWidgets import QApplication
from ui.main_window import MainWindow
from services.auth import AuthService
from ui.login_dialog import LoginDialog


def main() -> None:
    app = QApplication(sys.argv)

    if AuthService.is_enabled():
        dialog = LoginDialog()
        if dialog.exec_() != dialog.Accepted:
            sys.exit(0)

    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()