import serial
import time

arduino = serial.Serial("COM3", 9600, timeout=1)
time.sleep(2)  # Espera a que Arduino reinicie

while True:
    data = arduino.readline().decode().strip()
    if data:
        print("Dato recibido:", data)
