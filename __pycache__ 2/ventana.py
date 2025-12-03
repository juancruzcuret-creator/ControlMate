import serial
import threading
from PySide6.QtWidgets import QMainWindow
from PySide6.QtCore import QTimer
from qtmate import Ui_ControlMate   

class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_ControlMate()
        self.ui.setupUi(self)

        # --- Conectar al Arduino ---
        try:
            self.arduino = serial.Serial("COM3", 9600)  
        except:
            self.arduino = None
            print("No se pudo conectar al Arduino")

        # --- Timer para leer datos cada 300 ms ---
        self.timer = QTimer()
        self.timer.timeout.connect(self.leer_arduino)
        self.timer.start(300)

    def leer_arduino(self):
        
        if self.arduino is None:
            return

        if self.arduino.in_waiting > 0:
            linea = self.arduino.readline().decode("utf-8").strip()

            
            if "Temperatura" in linea:
                temp = linea.replace("Temperatura: ", "").replace(" °C", "")
                self.ui.IcdTemp.display(float(temp))

            
            if "Cebadas" in linea:
                numero = linea.replace("Cebadas: ", "").strip()
                try:
                    self.ui.labelContador.display(int(numero))
                except:
                    print("Error convirtiendo número de cebadas:", numero)

           

