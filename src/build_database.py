import os
import pickle
from deepface import DeepFace
from tqdm import tqdm  # Bară de progres (opțional, utilă la seturi mari de date)

# Calea către datasetul de imagini (structurat pe foldere/persoane)
DATASET_PATH = "data/raw"

# Fișierul unde vom salva embeddings-urile
OUTPUT = "data/embeddings.pkl"

# Dicționarul care va conține baza de date:
# {
#   "nume_persoana": [embedding1, embedding2, ...]
# }
database = {}

print("🚀 Încep generarea bazei de date...")

# ---------------------------------------------------
# CĂUTAREA TUTUROR IMAGINILOR DIN DATASET
# ---------------------------------------------------

# Listă în care vom salva toate căile imaginilor găsite
image_paths = []

# os.walk parcurge recursiv toate folderele și subfolderele
for root, dirs, files in os.walk(DATASET_PATH):
    for file in files:
        # Verificăm dacă fișierul este o imagine
        if file.lower().endswith(('.png', '.jpg', '.jpeg')):
            image_paths.append(os.path.join(root, file))

# Dacă nu am găsit nicio imagine, oprim programul
if not image_paths:
    print("❌ EROARE: Nu am găsit nicio imagine în 'data/raw'. Verifică descărcarea.")
    exit()

print(f"📸 Am găsit {len(image_paths)} imagini. Procesez...")

# ---------------------------------------------------
# GENERAREA EMBEDDINGS-URILOR PENTRU FIECARE IMAGINE
# ---------------------------------------------------

for img_path in image_paths:
    # Numele persoanei este considerat numele folderului părinte
    # Exemplu: data/raw/Brad_Pitt/img1.jpg → Brad_Pitt
    person_name = os.path.basename(os.path.dirname(img_path))
    
    print(f"Procesez: {person_name} -> {os.path.basename(img_path)}")

    try:
        # DeepFace.represent:
        # - detectează fața
        # - extrage embedding-ul (vector numeric)
        embeddings = DeepFace.represent(
            img_path=img_path,
            model_name="Facenet",        # Model de recunoaștere facială
            enforce_detection=False      # Nu dă eroare dacă nu detectează fața
        )
        
        # DeepFace returnează o listă de rezultate
        # Noi extragem embedding-ul primei fețe detectate
        emb = embeddings[0]["embedding"]

        # Dacă persoana nu există încă în baza de date, o adăugăm
        if person_name not in database:
            database[person_name] = []
        
        # Adăugăm embedding-ul la lista persoanei respective
        database[person_name].append(emb)

    except Exception as e:
        # Prindem orice eroare apărută la procesarea imaginii
        print(f"⚠️ Eroare la {img_path}: {e}")

# ---------------------------------------------------
# SALVAREA BAZEI DE DATE
# ---------------------------------------------------

if database:
    # Salvăm dicționarul folosind pickle
    with open(OUTPUT, "wb") as f:
        pickle.dump(database, f)

    print(f"\n✅ Baza de date salvată cu succes! Conține {len(database)} persoane.")
else:
    print("\n❌ Nu s-au putut genera embeddings. Baza de date este goală.")
