import sys

from PyQt6.QtWidgets import QApplication
from Apruvet_Controller.LoginController import LoginController
from Apruvet_Model.LoginModel import LoginModel
from Apruvet_Views.LoginView import LoginWindow


def main():
    app = QApplication(sys.argv)

    login_model = LoginModel()
    login_window = LoginWindow()
    login_controller = LoginController(login_window,login_model)
    login_window.show()

    sys.exit(app.exec())


if __name__ == '__main__':
    main()