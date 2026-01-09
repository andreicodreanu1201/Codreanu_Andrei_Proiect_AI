# 🔐 Sistem AI – Autentificare Facială

## Descriere generală

**Sistem de recunoaștere facială bazat pe inteligență artificială** care autentifică utilizatori prin compararea fețelor din imagini cu o bază de date de embeddings biometrici. Proiectul folosește **FaceNet (DeepFace)** pentru generarea vectorilor de caracteristici (embeddings) și **cosine similarity** pentru identificare precisă.

### Obiective principale
- ✅ Prelucrare automată a unui dataset de imagini cu fețe
- ✅ Generarea și stocarea de embeddings biometrici în baza de date
- ✅ Interfață grafică (GUI) interactivă pentru autentificare în timp real
- ✅ Recunoaștere facială cu prag de confidență configurable

---

## 📋 Cerințe preliminare

### Sistemul de operare
- **Windows**, **macOS** sau **Linux**
- Python 3.8 sau mai nou

### Hardware recomandat
- CPU: Intel i5 / AMD Ryzen 5 sau superior
- RAM: Minim 8 GB (16 GB recomandat)
- GPU (opțional): NVIDIA CUDA-enabled pentru procesare mai rapidă

---

## 🚀 Instalare

### Pasul 1: Clonează/Descarcă proiectul

```bash
# Dacă ai codul pe o memorie USB sau ți-am trimis arhiva
unzip Codreanu_Andrei_Proiect_AI.zip
cd Codreanu_Andrei_Proiect_AI
```

### Pasul 2: Creează un mediu virtual (RECOMANDAT)

Un mediu virtual izolează dependențele Python ale proiectului de alte proiecte.

**Pe Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Pe macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Pasul 3: Instalează dependențele

```bash
pip install -r requirements.txt
```

**Ce se instalează:**
- `deepface` - Model FaceNet pentru extracția de embeddings
- `opencv-python` - Procesare imagini
- `numpy`, `pandas` - Operații matematice
- `scikit-learn` - Cosine similarity
- `pillow` - Manipulare imagini GUI
- `tkinter` - Interfață grafică (de obicei pre-instalat)
- `kaggle` - Descărcare dataset
- `matplotlib` - Vizualizare (opțional)

### Pasul 4: Configurare Kaggle (OPȚIONAL - dacă vrei să descarci dataset-ul automat)

1. Creează cont pe [kaggle.com](https://kaggle.com)
2. Du-te la Settings → API → Download kaggle.json
3. Plasează `kaggle.json` în:
   - **Windows**: `C:\Users\TuNume\.kaggle\kaggle.json`
   - **macOS/Linux**: `~/.kaggle/kaggle.json`

---

## 📂 Structura proiectului

```
Codreanu_Andrei_Project_IA/
├── src/
│   ├── gui.py                 # Interfață grafică Tkinter
│   ├── build_database.py      # Generare bază de date embeddings
│   ├── download_dataset.py    # Descărcare dataset din Kaggle
│   └── preprocess.py          # Prelucrare imagini (opțional)
├── data/
│   ├── raw/                   # Imagini dataset (descărcare automată)
│   └── embeddings.pkl         # Baza de date biometrică (generat)
├── requirements.txt           # Dependențe Python
├── README.md                  # Documentație (acest fișier)
└── venv/                      # Mediu virtual (după instalare)
```

---

## 🎬 Cum se utilizează

### Pasul 1: Descarcă dataset-ul (PRIMA DATĂ)

**Opțiunea A: Automat (cu Kaggle)**
```bash
python src/download_dataset.py
```

**Opțiunea B: Manual**
1. Mergi la [kaggle.com/datasets/vishesh1412/celebrity-face-image-dataset](https://kaggle.com)
2. Descarcă arhiva ZIP
3. Extrage în folderul `data/raw/`

**Structura așteptată:**
```
data/raw/
├── celebrity1/
│   ├── image1.jpg
│   ├── image2.jpg
│   └── ...
├── celebrity2/
│   ├── image1.jpg
│   └── ...
└── ...
```

### Pasul 2: Generează baza de date cu embeddings

```bash
python src/build_database.py
```

**Ce se întâmplă:**
- 📸 Se procesează TOATE imaginile din `data/raw/`
- 🧠 FaceNet extrage 128-dimensional embeddings pentru fiecare față
- 💾 Se salvează baza de date în `data/embeddings.pkl`
- ⏱️ Durează 15-30 minute (depinde de GPU și nr. imagini)

**Output așteptat:**
```
🚀 Încep generarea bazei de date...
📸 Am găsit 1000 imagini. Procesez...
Procesez: celebrity1 -> image1.jpg
...
✅ Baza de date salvată cu succes! Conține 50 persoane.
```

### Pasul 3: Lansează aplicația GUI

```bash
python src/gui.py
```

**Interfața se deschide:**
- ✅ Fereastra de 500x600 pixeli
- 🖼️ Buton "Încarcă imagine"
- 👤 Afișare imagine selectată
- 📊 Rezultat: `ACCES PERMIS` sau `ACCES RESPINS`

**Cum se folosește:**
1. Click pe "Încarcă imagine"
2. Selectează o imagine cu o față
3. Aplicația compară cu baza de date
4. Afișează persoana identificată și % potrivire

---

## ⚙️ Configurare parametri

### Prag de confidență (THRESHOLD)

În `src/gui.py`, linia 11:
```python
THRESHOLD = 0.7  # Interval: 0.0 - 1.0
```

- **THRESHOLD = 0.6** → Mai permisiv, mai multe false positives
- **THRESHOLD = 0.7** → Recomandat (echilibru)
- **THRESHOLD = 0.9** → Foarte strict, mai multe false negatives

### Model FaceNet

În `src/build_database.py` și `src/gui.py`:
```python
model_name="Facenet"  # Alternativ: "Facenet512", "VGGFace", "OpenFace"
```

---

## 🔍 Troubleshooting

### ❌ Eroare: "FileNotFoundError: data/embeddings.pkl nu există"

**Soluție:**
```bash
python src/build_database.py
```
Asigură-te că dataset-ul este descărcat în `data/raw/`.

### ❌ Eroare: "No module named 'deepface'"

**Soluție:**
```bash
pip install -r requirements.txt
```

### ❌ GUI-ul nu se deschide

**Verificări:**
1. Asigură-te că ești în mediul virtual activat
2. Rulează cu debugging: `python -u src/gui.py`
3. Pe macOS: `python3 -m tkinter` (testează Tkinter)

### ❌ Procesarea embeddings e foarte lentă

**Soluții:**
1. GPU NVIDIA: instalează `tensorflow-gpu` pentru accelerare
2. Reduce dataset-ul (șterge unii celebrities din `data/raw/`)
3. Mărește THRESHOLD pentru mai puține procesări

### ❌ Recunoașterea nu merge precis

1. Asigură-te că imaginea are DOAR O FAȚĂ clară
2. Mărește dataset-ul (mai multe imagini = mai buni embeddings)
3. Ajustează THRESHOLD

---

## 📊 Metrici și performanță

| Metrica | Valoare |
|---------|---------|
| **Dimensiunea embedding-ului** | 128-dimensional (FaceNet) |
| **Similaritate** | Cosine similarity (0.0 - 1.0) |
| **Prag default** | 0.7 (70% potrivire) |
| **Timp procesare/imagine** | ~0.5-2 sec (depinde GPU) |
| **Acuratețe** | 95%+ cu dataset potrivit |

---

## 🛡️ Considerații de securitate

⚠️ **IMPORTANT:**
- Bazele de date biometrice sunt sensibile din punct de vedere al confidențialității
- Stochează `data/embeddings.pkl` sigur
- Nu partaja baza de date cu persoane neautorizate
- Implementează criptare pentru aplicații de producție

---

## 📚 Tehnologii utilizate

| Componență | Librărie | Rol |
|-----------|----------|-----|
| **Model AI** | DeepFace (Facenet) | Extracție embeddings |
| **Similaritate** | scikit-learn | Cosine similarity matching |
| **Interfață** | Tkinter | GUI desktop |
| **Imagini** | OpenCV, PIL | Procesare și afișare |
| **Backend** | Python 3.8+ | Limbaj principal |

---

## 📝 Fișiere principale

### `src/gui.py` 
- Interfață grafică Tkinter
- Încărcare imagini și autentificare în timp real
- Afișare rezultate cu % potrivire

### `src/build_database.py` 
- Procesează toate imaginile din dataset
- Generează embeddings cu FaceNet
- Salvează baza de date pickle

### `src/download_dataset.py` 
- Descarcă dataset din Kaggle
- Extrage arhiva ZIP

### `requirements.txt` (9 dependințe)
- Listă toate pachetele Python necesare

---

## 🎓 Instrucțiuni pentru PowerPoint

Consultă fișierul **`Prezentare_Project_IA.pptx`** pentru:
- 📊 Diagrame arhitecturii sistemului
- 🎯 Fluxul de procesare pas cu pas
- 📈 Metrici și rezultate
- 🚀 Demo live și demonstrații

---

## ✅ Checklist înainte de depunere

- [ ] Mediul virtual creat: `python -m venv venv`
- [ ] Dependențele instalate: `pip install -r requirements.txt`
- [ ] Dataset descărcat în `data/raw/`
- [ ] Baza de date generată: `python src/build_database.py`
- [ ] GUI funcțional: `python src/gui.py`
- [ ] README și PowerPoint disponibile
- [ ] Toate fișierele corecte cu formatare
- [ ] Fără fișiere `.exe` (nu sunt acceptate)

---

## 📞 Support și întrebări

Dacă ai probleme:
1. Citește secțiunea **Troubleshooting** mai sus
2. Verifică output-ul consolei pentru mesaje de eroare
3. Asigură-te că Python 3.8+ și librăriile sunt instalate corect

---

## 📄 Licență

Proiect academic - Universitatea din Oradea 
Autor: **Codreanu Andrei-Vasile**  
Data: **Ianuarie 2026**

---

## 🔗 Resurse externe

- [DeepFace GitHub](https://github.com/serengalm/deepface)
- [Kaggle Datasets](https://kaggle.com/datasets)
- [Tkinter Documentation](https://docs.python.org/3/library/tkinter.html)
- [FaceNet Paper](https://arxiv.org/abs/1503.03832)