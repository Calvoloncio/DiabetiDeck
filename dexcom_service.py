import json
import os
import threading
import time
from datetime import datetime, timezone
from getpass import getpass
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import keyring
from pydexcom import Dexcom

HOST = "127.0.0.1"
PORT = 8765
INTERVALO = 60

print("=== DiabetiDeck: conexión con Dexcom ===")
usuario = os.getenv("DEXCOM_USERNAME", "").strip()
contrasena = os.getenv("DEXCOM_PASSWORD", "")
region = os.getenv("DEXCOM_REGION", "").strip().lower()

if not usuario:
    usuario = keyring.get_password("DiabetiDeck Dexcom", "username") or ""
if not contrasena:
    contrasena = keyring.get_password("DiabetiDeck Dexcom", "password") or ""

if not usuario:
    usuario = input("Correo de Dexcom: ").strip()
if not contrasena:
    contrasena = getpass("Contraseña de Dexcom: ")

if usuario and contrasena:
    try:
        keyring.set_password("DiabetiDeck Dexcom", "username", usuario)
        keyring.set_password("DiabetiDeck Dexcom", "password", contrasena)
    except Exception as error:
        print("No se pudieron guardar las credenciales:", type(error).__name__)

region = region or "ous"
if region not in {"us", "ous", "jp"}:
    print("Región Dexcom no válida. Usa us, ous o jp.")
    region = "ous"

estado = {
    "ok": False,
    "value": None,
    "trend": "",
    "timestamp": None,
    "error": "Esperando la primera lectura"
}
bloqueo = threading.Lock()


def consultar_dexcom():
    try:
        dexcom = Dexcom(
            username=usuario,
            password=contrasena,
            region=region
        )

        while True:
            try:
                lectura = dexcom.get_current_glucose_reading()

                if lectura is None:
                    lectura = dexcom.get_latest_glucose_reading()

                if lectura is None:
                    raise RuntimeError("No hay lecturas disponibles")

                fecha = lectura.datetime
                if fecha.tzinfo is None:
                    fecha = fecha.replace(tzinfo=timezone.utc)

                fecha_utc = fecha.astimezone(timezone.utc)
                edad = (datetime.now(timezone.utc) - fecha_utc).total_seconds()

                nuevo_estado = {
                    "ok": edad <= 420,
                    "value": lectura.value,
                    "trend": str(lectura.trend_arrow),
                    "timestamp": fecha.isoformat(),
                    "age_seconds": max(0, int(edad)),
                    "error": None if edad <= 420 else "Lectura antigua"
                }

                with bloqueo:
                    estado.update(nuevo_estado)

                print(
                    "Lectura recibida. Antigüedad:",
                    max(0, int(edad)),
                    "segundos"
                )

            except Exception as error:
                with bloqueo:
                    estado["ok"] = False
                    estado["error"] = type(error).__name__
                print("Error consultando Dexcom:", type(error).__name__)

            time.sleep(INTERVALO)

    except Exception as error:
        with bloqueo:
            estado["ok"] = False
            estado["error"] = type(error).__name__
        print("No se pudo iniciar la conexión:", type(error).__name__)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/glucose":
            self.send_error(404)
            return

        with bloqueo:
            respuesta = dict(estado)

        contenido = json.dumps(respuesta).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(contenido)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(contenido)

    def log_message(self, format, *args):
        pass


threading.Thread(target=consultar_dexcom, daemon=True).start()

servidor = ThreadingHTTPServer((HOST, PORT), Handler)
print(f"Servicio local activo en http://{HOST}:{PORT}/glucose")
print("Deja esta ventana abierta mientras uses DiabetiDeck.")
servidor.serve_forever()
