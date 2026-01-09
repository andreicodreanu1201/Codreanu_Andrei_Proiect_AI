import tkinter as tk

# Test rapid pentru a verifica dacă GUI-ul pornește
print("GUI loaded")

from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import pickle
import numpy as np
from deepface import DeepFace
from sklearn.metrics.pairwise import cosine_similarity

# ---------------------------------------------------
# CONFIGURĂRI
# ---------------------------------------------------

# Calea către baza de date cu embeddings
DB_PATH = "data/embeddings.pkl"

# Pragul minim de similaritate pentru autentificare
# Valori tipice: 0.6 – 0.75
THRESHOLD = 0.7

# ---------------------------------------------------
# CLASA PRINCIPALĂ A APLICAȚIEI
# ---------------------------------------------------

class FaceAuthApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem AI – Recunoaștere Facială")
        self.root.geometry("500x600")

        # Titlu aplicație
        tk.Label(
            root,
            text="Recunoaștere Facială",
            font=("Arial", 16)
        ).pack(pady=10)

        # Label pentru afișarea imaginii încărcate
        self.image_label = tk.Label(root)
        self.image_label.pack(pady=10)

        # Label pentru afișarea rezultatului autentificării
        self.result_label = tk.Label(root, font=("Arial", 14))
        self.result_label.pack(pady=20)

        # Buton pentru încărcarea imaginii
        tk.Button(
            root,
            text="Încarcă imagine",
            command=self.load_image,
            width=20,
            height=2
        ).pack(pady=10)

        # ---------------------------------------------------
        # ÎNCĂRCAREA BAZEI DE DATE CU EMBEDDINGS
        # ---------------------------------------------------

        with open(DB_PATH, "rb") as f:
            self.database = pickle.load(f)

            # Mesaje de debug pentru verificare
            print(f"Număr persoane în baza de date: {len(self.database)}")
            print(f"Nume persoane: {list(self.database.keys())}")

    # ---------------------------------------------------
    # ÎNCĂRCARE IMAGINE DIN SISTEM
    # ---------------------------------------------------

    def load_image(self):
        # Deschide dialogul pentru selectarea imaginii
        path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.jpg *.png *.jpeg")]
        )

        # Dacă utilizatorul anulează
        if not path:
            return

        # Deschidem imaginea și o redimensionăm pentru afișare
        img = Image.open(path).resize((250, 250))
        photo = ImageTk.PhotoImage(img)

        # Afișăm imaginea în interfață
        self.image_label.configure(image=photo)
        self.image_label.image = photo  # prevenim garbage collection

        # Pornim procesul de autentificare
        self.authenticate(path)

    # ---------------------------------------------------
    # AUTENTIFICARE FACIALĂ
    # ---------------------------------------------------

    def authenticate(self, image_path):
        try:
            # Extragem embedding-ul feței din imaginea de test
            test_emb = DeepFace.represent(
                img_path=image_path,
                model_name="Facenet",
                enforce_detection=False
            )[0]["embedding"]
        except:
            # Dacă fața nu poate fi detectată
            messagebox.showerror("Eroare", "Fața nu a putut fi detectată")
            return

        best_match = None
        best_score = 0

        # ---------------------------------------------------
        # COMPARAREA CU BAZA DE DATE
        # ---------------------------------------------------

        for person, embeddings in self.database.items():
            # Calculăm similaritatea cosine între embedding-ul de test
            # și toate embedding-urile persoanei
            score = np.max(
                cosine_similarity([test_emb], embeddings)
            )

            # Păstrăm cea mai bună potrivire
            if score > best_score:
                best_score = score
                best_match = person

        # ---------------------------------------------------
        # DECIZIA FINALĂ
        # ---------------------------------------------------

        if best_score >= THRESHOLD:
            self.result_label.config(
                text=(
                    f"✅ {best_match}\n"
                    f"Potrivire: {best_score*100:.2f}%\n"
                    f"ACCES PERMIS"
                ),
                fg="green"
            )
        else:
            self.result_label.config(
                text=(
                    f"❌ Nicio potrivire\n"
                    f"{best_score*100:.2f}%\n"
                    f"ACCES RESPINS"
                ),
                fg="red"
            )

# ---------------------------------------------------
# PORNIRE APLICAȚIE
# ---------------------------------------------------

if __name__ == "__main__":
    root = tk.Tk()
    FaceAuthApp(root)
    root.mainloop()
