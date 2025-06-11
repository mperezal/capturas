import pyautogui
import time
import os
from datetime import datetime

# Intervalo entre capturas (2 minutos = 120 segundos)
INTERVALO = 120

# Horario de funcionamiento
HORA_INICIO = "06:30"
HORA_FIN = "21:00"

def dentro_de_horario():
    ahora = datetime.now().time()
    inicio = datetime.strptime(HORA_INICIO, "%H:%M").time()
    fin = datetime.strptime(HORA_FIN, "%H:%M").time()
    return inicio <= ahora <= fin

def obtener_directorio_actual():
    fecha = datetime.now().strftime("%Y-%m-%d")
    directorio = os.path.join("capturas", fecha)
    os.makedirs(directorio, exist_ok=True)
    return directorio

while True:
    if dentro_de_horario():
        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        carpeta_dia = obtener_directorio_actual()
        filename = os.path.join(carpeta_dia, f"captura_{timestamp}.png")
        screenshot = pyautogui.screenshot()
        screenshot.save(filename)
        print(f"[{timestamp}] Captura guardada en: {filename}")
    else:
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Fuera de horario. Esperando...")

    time.sleep(INTERVALO)


