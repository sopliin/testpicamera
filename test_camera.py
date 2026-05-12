import cv2

def main():
    # Pipeline de GStreamer para capturar desde libcamera (compatible con rpicam)
    # Ajusta width y height según necesites
    pipeline = (
        "libcamerasrc ! "
        "video/x-raw, width=640, height=480, framerate=30/1 ! "
        "videoconvert ! "
        "appsink"
    )

    # Inicializar la captura
    cap = cv2.VideoCapture(pipeline, cv2.CAP_GSTREAMER)

    if not cap.isOpened():
        print("Error: No se pudo abrir la cámara.")
        return

    print("Cámara abierta. Presiona 'q' para salir.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # --- AQUÍ EMPIEZA EL PROCESAMIENTO ---
        # Ejemplo: Convertir a escala de grises
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Ejemplo: Dibujar un texto sobre la imagen original
        cv2.putText(frame, "Arducam UC609 OK", (10, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        # -------------------------------------

        # Mostrar los resultados
        cv2.imshow("Frame Original", frame)
        cv2.imshow("Procesamiento (Gris)", gray)

        # Salir con la tecla 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
