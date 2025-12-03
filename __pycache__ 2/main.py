from PySide6.QtWidgets import QApplication
from login import VentanaLogin
import sys

app = QApplication(sys.argv)
login = VentanaLogin()
login.show()
sys.exit(app.exec())
