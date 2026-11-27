# capturas

Capturas periódicas de pantalla para registro de jornada (uso propio).

- `trabajo.py`: captura con `pyautogui` cada 120 s, de 06:30 a 21:00, en `capturas/YYYY-MM-DD/captura_*.png`
- `trabajo.bat`: lanza el script · `fondo.vbs` + `ejecuta.bat`: lanzan en segundo plano en Windows

## Uso
```bat
pip install pyautogui
python trabajo.py
```

> Aviso: solo para equipos propios y con consentimiento. Revisa `INTERVALO`, `HORA_INICIO` y `HORA_FIN` en `trabajo.py`.
