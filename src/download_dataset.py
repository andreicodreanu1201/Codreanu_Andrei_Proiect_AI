import os
import zipfile

# Numele datasetului de pe Kaggle (format: utilizator/nume-dataset)
DATASET = "vishesh1412/celebrity-face-image-dataset"

# Directorul unde vom descărca și extrage datasetul
DEST = "data/raw"

# Creăm directorul de destinație dacă nu există deja
os.makedirs(DEST, exist_ok=True)

# ---------------------------------------------------
# DESCĂRCAREA DATASETULUI DE PE KAGGLE
# ---------------------------------------------------

# Comandă shell pentru descărcarea datasetului folosind Kaggle CLI
# -d specifică datasetul
# -p specifică folderul de destinație
os.system(f"kaggle datasets download -d {DATASET} -p {DEST}")

# ---------------------------------------------------
# EXTRAGEREA ARHIVEI ZIP
# ---------------------------------------------------

# Parcurgem toate fișierele din folderul DEST
for file in os.listdir(DEST):
    # Verificăm dacă fișierul este o arhivă ZIP
    if file.endswith(".zip"):
        # Deschidem arhiva ZIP în modul citire
        with zipfile.ZipFile(os.path.join(DEST, file), "r") as zip_ref:
            # Extragem toate fișierele din arhivă în folderul DEST
            zip_ref.extractall(DEST)
