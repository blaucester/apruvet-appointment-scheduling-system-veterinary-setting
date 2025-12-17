from PyQt6.QtWidgets import QApplication
from Apruvet_Views.ReceptionistView.OldReceptionistView import ReceptionistMainWindow
from Apruvet_Views.AdminView.AdminView import AdminMainWindow
from Apruvet_Controller.ReceptionistController import ReceptionistController
from Apruvet_Controller.AdminController import AdminController
from Apruvet_Model.ReceptionistModel import ReceptionistModel
from Apruvet_Model.AdminModel import AdminModel


class LoginController:
    def __init__(self, view, model):
        self.main_window = None
        self.current_controller = None
        self.view = view
        self.model = model
        self.view.login_button.clicked.connect(self.login_clicked)

    def login_clicked(self):
        username = self.view.le_username.text()
        password = self.view.le_password.text()

        if not username or not password:
            self.view.loginfail(2)
            return

        result, role, staff_id = self.model.check_login(username, password)

        if result:
            self.view.loginsuccess()
            self.redirect(role, staff_id)
            self.view.hide()
        elif role == "inactive":
            self.view.login_inactive()
        else:
            self.view.loginfail(1)

    def redirect(self, role, staff_id):
        app = QApplication.instance()

        role_map = {
            'admin': (AdminModel, AdminController, AdminMainWindow),
            'receptionist': (ReceptionistModel, ReceptionistController, ReceptionistMainWindow),
        }

        if role in role_map:
            model_cls, controller_cls, view_cls = role_map[role]

            try:

                model_instance = model_cls()

                if role == 'receptionist':
                    controller_instance = controller_cls(
                        model=model_instance,
                        receptionist_id=staff_id
                    )
                else:
                    controller_instance = controller_cls(model=model_instance)
                self.main_window = view_cls(controller_instance)
                self.main_window.show()
                self.main_window.raise_()
                self.main_window.activateWindow()

            except Exception as e:
                print(e)
                import traceback
                traceback.print_exc()