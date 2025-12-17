from PyQt6.QtWidgets import (
    QMainWindow,
    QLabel, QPushButton, QLineEdit,
    QWidget, QVBoxLayout, QMessageBox
)
from PyQt6.QtGui import (
    QFont,
    QIcon,
    QPixmap
)

from PyQt6.QtCore import Qt
from JanJanFont import bruno

class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        #jframe haha
        self.le_password = QLineEdit()
        self.le_username = QLineEdit()
        self.login_button = QPushButton()
        self.setWindowTitle("\"Also try Minecraft!\" - ApruVET")
        self.setGeometry(480,300,600,400)
        self.setFixedSize(600,400)
        self.setWindowIcon(QIcon("./Images/windowicon.png"))
        self.initBG()
        self.initLayout()

    def showEvent(self, event):
        self.clear_fields()
        super().showEvent(event)

    def clear_fields(self):
        self.le_username.clear()
        self.le_password.clear()
        self.le_username.setFocus()

    def initBG(self):
        # background
        bg = QLabel(self)
        bg.setGeometry(0, 0, 600, 400)

        bg_pixmap = QPixmap("./Images/loginbg.png")
        bg.setPixmap(bg_pixmap)

        bg.setScaledContents(True)

    def initLayout(self):
        cw = QWidget()
        self.setCentralWidget(cw)

        ln_edit_ss ="""
        QLineEdit {
            color: #4F4F4F;
            background-color: #DCDCDC;
            border: 2px solid #4F4F4F;
            border-radius: 10px;
            padding-left: 10px;
            font-weight: bold;
            font-style: italic;
        }
        """
        login_ss ="""
        QPushButton {
            background-color: #2A4188;
            color: #FAFAFE;
            border: 2px solid #2C4AA6;
            border-radius: 10px;
        }
        QPushButton:hover {
            background-color: #4C6BC8;
        }
        QPushButton:pressed {
            background-color: #93A6E0;
        }
        """

        login_font = bruno()
        # button
        self.login_button.setText("Login")
        self.login_button.setFont(QFont(login_font, 18))
        self.login_button.setStyleSheet(login_ss)
        self.login_button.setFixedWidth(399)
        self.login_button.setFixedHeight(40)

        # line edits
        self.le_username.setFont(QFont("Courier New", 18))
        self.le_username.setStyleSheet(ln_edit_ss)
        self.le_username.setPlaceholderText("Username")
        self.le_username.setFixedWidth(399)
        self.le_username.setFixedHeight(40)

        self.le_password.setFont(QFont("Courier New", 18))
        self.le_password.setStyleSheet(ln_edit_ss)
        self.le_password.setPlaceholderText("Password")
        self.le_password.setFixedWidth(399)
        self.le_password.setFixedHeight(40)

        self.le_password.setEchoMode(QLineEdit.EchoMode.Password)

        # vbox layout
        vbox = QVBoxLayout()
        vbox.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        vbox.addStretch(2)

        vbox.addWidget(self.le_username)
        vbox.addSpacing(15)

        vbox.addWidget(self.le_password)
        vbox.addSpacing(45)

        vbox.addWidget(self.login_button)
        vbox.addStretch(1)

        cw.setLayout(vbox)

    def loginsuccess(self):
        custom_ss = """
                    QMessageBox {
                        background-color: #2A4188;    
                        border: 4px solid #28A745;    
                        border-radius: 10px;
                        color: #FAFAFE;
                    }

                    QMessageBox QLabel {
                        color: #FAFAFE;
                        font-family: Courier New;
                        font-size: 18pt;
                        font-weight: bold;
                        padding-top: 10px;
                        padding-bottom: 10px;
                    }

                    QPushButton {
                        background-color: #1C7430;
                        color: #FAFAFE;
                        border: 2px solid #E8ECF9;
                        border-radius: 10px;
                        padding: 5px 15px;

                        font-family: Courier New;
                        font-size: 12pt;
                        font-weight: 500;
                    }

                    QPushButton:hover {
                        background-color: #37AF53;
                    }

                    QPushButton:pressed {
                        background-color: #82D295;
                    }

                    """

        msg = QMessageBox()
        msg.setWindowTitle("Login Success")
        msg.setText("Login successful!")
        msg.setIcon(QMessageBox.Icon.Information)
        msg.setStandardButtons(QMessageBox.StandardButton.Ok)
        msg.setStyleSheet(custom_ss)

        msg.exec()

    def login_inactive(self):
        custom_ss = """
            QMessageBox {
                background-color: #2A4188;    
                border: 4px solid #F39C12;    
                border-radius: 10px;
                color: #FAFAFE;
            }

            QMessageBox QLabel {
                color: #FAFAFE;
                font-family: Courier New;
                font-size: 18pt;
                font-weight: bold;
                padding-top: 10px;
                padding-bottom: 10px;
            }

            QPushButton {
                background-color: #F39C12;
                color: #2A4188;
                border: 2px solid #E8ECF9;
                border-radius: 10px;
                padding: 5px 15px;

                font-family: Courier New;
                font-size: 12pt;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #F7DC6F;
            }

            QPushButton:pressed {
                background-color: #FCF3CF;
            }

            """

        msg = QMessageBox()
        msg.setWindowTitle("Account Inactive")
        msg.setText("This account has been deactivated.\nPlease contact an administrator.")
        msg.setIcon(QMessageBox.Icon.Warning)
        msg.setStandardButtons(QMessageBox.StandardButton.Ok)
        msg.setStyleSheet(custom_ss)

        msg.exec()

        self.le_username.clear()
        self.le_password.clear()

    def loginfail(self, ertype):

        custom_ss = """
            QMessageBox {
                background-color: #2A4188;    
                border: 4px solid #D63A3A;    
                border-radius: 10px;
                color: #FAFAFE;
            }

            QMessageBox QLabel {
                color: #FAFAFE;
                font-family: Courier New;
                font-size: 18pt;
                font-weight: bold;
                padding-top: 10px;
                padding-bottom: 10px;
            }
            
            QPushButton {
                background-color: #AB2E2E;
                color: #FAFAFE;
                border: 2px solid #E8ECF9;
                border-radius: 10px;
                padding: 5px 15px;
            
                font-family: Courier New;
                font-size: 12pt;
                font-weight: bold;
            }
            
            QPushButton:hover {
                background-color: #DA4B4B;
            }
            
            QPushButton:pressed {
                background-color: #EB9595;
            }
            
            """

        if ertype == 1:
            msg = QMessageBox()
            msg.setWindowTitle("Login Failed")
            msg.setText("ACCOUNT DOES NOT EXIST")
            msg.setIcon(QMessageBox.Icon.Critical)
            msg.setStandardButtons(QMessageBox.StandardButton.Ok)
            msg.setStyleSheet(custom_ss)

            msg.exec()

            self.le_username.clear()
            self.le_password.clear()

        elif ertype == 2:
            msg = QMessageBox()
            msg.setWindowTitle("Login Failed")
            msg.setText("MISSING VALUES")
            msg.setIcon(QMessageBox.Icon.Critical)
            msg.setStandardButtons(QMessageBox.StandardButton.Ok)
            msg.setStyleSheet(custom_ss)

            msg.exec()

            self.le_username.clear()
            self.le_password.clear()