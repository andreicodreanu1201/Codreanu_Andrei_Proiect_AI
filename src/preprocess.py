import cv2

def preprocess_image(img_path):
    """
    Încarcă și preprocesează o imagine pentru recunoaștere facială.

    Pași:
    1. Citește imaginea de pe disc
    2. Convertește din BGR (OpenCV) în RGB
    3. Redimensionează imaginea la 160x160 pixeli
       (dimensiune standard pentru FaceNet)

    Returnează:
    - imaginea procesată sub formă de array NumPy (RGB, 160x160)
    """

    # Citim imaginea folosind OpenCV (implicit în format BGR)
    img = cv2.imread(img_path)

    # Convertim imaginea din BGR în RGB
    # DeepFace / FaceNet lucrează cu imagini RGB
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Redimensionăm imaginea la 160x160 pixeli
    # Aceasta este dimensiunea standard pentru modelul FaceNet
    img = cv2.resize(img, (160, 160))

    # Returnăm imaginea preprocesată
    return img
