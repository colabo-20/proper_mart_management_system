import sys
from PyQt5.QtWidgets import QApplication
from views.login_window import LoginWindow
from views.styles.theme import apply_theme


def main():
    app = QApplication(sys.argv)
    apply_theme(app)

    login = LoginWindow()
    login.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
