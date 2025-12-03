# loginqt.py
from PySide6.QtWidgets import (QWidget, QMainWindow, QLabel, QLineEdit,
                               QPushButton, QVBoxLayout, QHBoxLayout)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setWindowTitle("Login - ControlMate")
        MainWindow.resize(600, 300)

        central = QWidget(MainWindow)
        MainWindow.setCentralWidget(central)

        # Widgets
        self.txtNombre = QLineEdit(central)
        self.txtNombre.setObjectName("txtNombre")
        self.txtNombre.setPlaceholderText("Nombre")

        self.txtMail = QLineEdit(central)
        self.txtMail.setObjectName("txtMail")
        self.txtMail.setPlaceholderText("Correo")

        self.txtPass = QLineEdit(central)
        self.txtPass.setObjectName("txtPass")
        self.txtPass.setEchoMode(QLineEdit.Password)
        self.txtPass.setPlaceholderText("Contraseña")

        self.btnLogin = QPushButton("Iniciar sesion", central)
        self.btnLogin.setObjectName("btnLogin")

        self.btnRegistro = QPushButton("Registrar", central)
        self.btnRegistro.setObjectName("btnRegistro")

        self.lblError = QLabel("", central)
        self.lblError.setObjectName("lblError")

        # Layout
        v = QVBoxLayout()
        v.addWidget(self.txtNombre)
        v.addWidget(self.txtMail)
        v.addWidget(self.txtPass)

        h = QHBoxLayout()
        h.addWidget(self.btnLogin)
        h.addWidget(self.btnRegistro)

        v.addLayout(h)
        v.addWidget(self.lblError)

        central.setLayout(v)

