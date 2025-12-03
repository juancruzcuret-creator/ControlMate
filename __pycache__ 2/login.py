import json
import os
from PySide6.QtWidgets import QMainWindow
from loginqt import Ui_MainWindow
from ventana import Ventana

class VentanaLogin(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.btnLogin.clicked.connect(self.login)
        self.ui.btnRegistro.clicked.connect(self.registrar)

    def login(self):
        nombre = self.ui.txtNombre.text()
        mail = self.ui.txtMail.text()
        passwd = self.ui.txtPass.text()

        if not os.path.exists("users.json"):
            self.ui.lblError.setText("No hay usuarios registrados.")
            return
        
        with open("users.json", "r") as f:
            data = json.load(f)

        if mail in data and data[mail]["password"] == passwd:
            self.ui.lblError.setText("")

            self.hide()
            self.ventana = Ventana()
            self.ventana.show()
        else:
            self.ui.lblError.setText("Datos incorrectos.")

    def registrar(self):
        nombre = self.ui.txtNombre.text()
        mail = self.ui.txtMail.text()
        passwd = self.ui.txtPass.text()

        if mail == "" or passwd == "":
            self.ui.lblError.setText("Complete todos los campos.")
            return
        
        if os.path.exists("users.json"):
            with open("users.json", "r") as f:
                data = json.load(f)
        else:
            data = {}

        data[mail] = {"nombre": nombre, "password": passwd}

        with open("users.json", "w") as f:
            json.dump(data, f, indent=4)

        self.ui.lblError.setText("Usuario registrado con éxito.")

