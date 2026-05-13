import cv2
import numpy as np
from picamera2 import Picamera2

# 1. Inicializar la cámara
picam2 = Picamera2()

# 2. Configurar la resolución y el formato (BGR24 es el nativo de OpenCV)
config = picam2.create_preview_configuration(main={"format": 'BGR24', "size": (640, 480)})
picam2.configure(config)

# 3. Arrancar la cámara
picam2.start()

print("Cámara iniciada con Picamera2. Presiona 'q' para salir.")

try:
    while True:
        # Captura el frame directamente como un array de NumPy (listo para OpenCV)
        frame = picam2.capture_array()

        # --- AQUÍ TU PROCESAMIENTO ---
        # Ejemplo: Invertir colores o detección de bordes
        procesado = cv2.Canny(frame, 100, 200)

        # Mostrar los resultados
        cv2.imshow("Original - Arducam UC609", frame)
        cv2.imshow("Procesamiento (Canny)", procesado)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

except KeyboardInterrupt:
    pass

# 4. Limpiar al salir
picam2.stop()
cv2.destroyAllWindows()
