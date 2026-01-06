import cv2
import face_recognition as fr

# Cargar imágenes
foto_control = fr.load_image_file("Foto A.jpg")
foto_prueba = fr.load_image_file("Foto C.jpg")

# Convertir de BGR a RGB
foto_control = cv2.cvtColor(foto_control, cv2.COLOR_BGR2RGB)
foto_prueba = cv2.cvtColor(foto_prueba, cv2.COLOR_BGR2RGB)

# Localizar y codificar cara control
lugar_cara_A = fr.face_locations(foto_control)[0]
cara_codificada_A = fr.face_encodings(foto_control)[0]

# Localizar y codificar cara prueba
lugar_cara_B = fr.face_locations(foto_prueba)[0]
cara_codificada_B = fr.face_encodings(foto_prueba)[0]

# Dibujar rectángulos
cv2.rectangle(
    foto_control,
    (lugar_cara_A[3], lugar_cara_A[0]),
    (lugar_cara_A[1], lugar_cara_A[2]),
    (255, 0, 0),
    2
)

cv2.rectangle(
    foto_prueba,
    (lugar_cara_B[3], lugar_cara_B[0]),
    (lugar_cara_B[1], lugar_cara_B[2]),
    (255, 0, 0),
    2
)

# Comparación facial
resultado = fr.compare_faces([cara_codificada_A], cara_codificada_B, 0.6)[0]
distancia = fr.face_distance([cara_codificada_A], cara_codificada_B)[0]

# Texto para mostrar
texto = "MISMA PERSONA" if resultado else "PERSONA DIFERENTE"

cv2.putText(
    foto_prueba,
    f"{texto} ({round(distancia, 2)})",
    (50, 50),
    cv2.FONT_HERSHEY_COMPLEX,
    1,
    (0, 255, 0) if resultado else (0, 0, 255),
    2
)

# Mostrar imágenes
cv2.imshow("Foto control", foto_control)
cv2.imshow("Foto prueba", foto_prueba)

# Mantener ventana abierta
cv2.waitKey(0)
cv2.destroyAllWindows()
