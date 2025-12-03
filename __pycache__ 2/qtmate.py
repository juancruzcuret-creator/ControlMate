 #qtmate.py
from PySide6.QtWidgets import (QWidget, QMainWindow, QLabel, QPushButton,
                               QLCDNumber, QVBoxLayout, QHBoxLayout)

class Ui_ControlMate(object):
    def setupUi(self, ControlMate):
        ControlMate.setWindowTitle("ControlMate")
        ControlMate.resize(800, 500)

        central = QWidget(ControlMate)
        ControlMate.setCentralWidget(central)

        # Widgets (nombres usados por ventana.py)
        self.label_title = QLabel("Temperatura Actual", central)

        self.IcdTemp = QLCDNumber(central)
        self.IcdTemp.setObjectName("IcdTemp")

        self.label_mates = QLabel("Mates cebados", central)

        self.labelContador = QLCDNumber(central)
        self.labelContador.setObjectName("labelContador")

        self.btnConectar = QPushButton("IniciarMonitoreo", central)
        self.btnConectar.setObjectName("btnConectar")

        # Layout
        v = QVBoxLayout()
        v.addWidget(self.label_title)
        v.addWidget(self.IcdTemp)

        v.addWidget(self.label_mates)
        v.addWidget(self.labelContador)

        v.addWidget(self.btnConectar)

        central.setLayout(v)