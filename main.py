import re
import signal
import sys
import time
import tkinter as tk
from PIL import ImageGrab, Image
import pytesseract


# Manejador de interrupciones
def def_handler(sig, frame):
    print("\n\n[!] Saliendo...\n")
    sys.exit(1)


signal.signal(signal.SIGINT, def_handler)


# Función para procesar la imagen y extraer el texto
def procesar_imagen(imagen, idioma='eng'):
    texto = pytesseract.image_to_string(imagen, lang=idioma)
    texto_sanitizado = re.sub(r'[^a-zA-Z\s]', '', texto).strip()
    texto_sanitizado = "\n".join([line.strip() for line in texto_sanitizado.split("\n")])

    with open("output.txt", "w", encoding="utf-8") as archivo:
        archivo.write(texto_sanitizado)

    print("Texto extraído y guardado.")


# Crear ventana oculta para el explorador de archivos
tk.Tk().withdraw()

# Variable para almacenar la última imagen procesada y evitar repeticiones
ultima_imagen = None

print("Monitoreando el portapapeles... (Presiona Ctrl+C para detener)")

while True:
    imagen = ImageGrab.grabclipboard()

    if isinstance(imagen, Image.Image):
        # Convertir la imagen a bytes para compararla con la última procesada
        imagen_bytes = imagen.tobytes()

        if imagen_bytes != ultima_imagen:
            imagen = imagen.convert("RGB")  # Convertir a un formato estándar
            procesar_imagen(imagen)
            ultima_imagen = imagen_bytes  # Guardar la última imagen procesada
        else:
            print("La imagen ya fue procesada anteriormente.")

    time.sleep(1)  # Espera 1 segundos antes de revisar de nuevo
