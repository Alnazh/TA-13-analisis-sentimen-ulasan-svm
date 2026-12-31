# UlasanCek - Analisis Sentimen Ulasan Marketplace (SVM)

![Python](https://img.shields.io/badge/Python-3.10-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-web-black?style=flat-square&logo=flask)
![scikit-learn](https://img.shields.io/badge/scikit--learn-SVM-orange?style=flat-square&logo=scikit-learn)
![Akurasi](https://img.shields.io/badge/Akurasi-92.77%25-yellowgreen?style=flat-square)

Aplikasi web berbasis Flask untuk menentukan apakah ulasan produk marketplace berbahasa Indonesia bernada **positif** atau **negatif**, memakai **Support Vector Machine (SVM)** dan TF-IDF. Aplikasi juga menampilkan **pengaruh tiap kata** dan **tahapan pembersihan teks**. Proyek ini adalah Tugas Akhir 13 (TA-13) mata kuliah Pembelajaran Mesin.

---

## Fitur Aplikasi

- **Cek Sentimen** - tulis ulasan sendiri atau pakai tombol contoh (Puas, Kecewa, Campuran, Negasi)
- **Meteran Skor** - posisi ulasan terhadap batas keputusan SVM
- **Pengaruh Kata** - perubahan skor jika sebuah kata dihapus
- **Tahapan Teks** - hasil setiap langkah preprocessing
- **Riwayat** - lima pengecekan terakhir
- **Halaman Penjelasan** - cara kerja, performa model, dan isi dataset

---

## Halaman

| Halaman | Alamat | Isi |
|---|---|---|
| Beranda | `/#beranda` | Pengenalan dan ringkasan model |
| Coba | `/#coba` | Formulir dan hasil prediksi |
| Cara kerja | `/#cara` | Tahapan, ilustrasi SVM, dan istilah |
| Performa | `/#performa` | Confusion Matrix dan grafik perbandingan |
| Dataset | `/#dataset` | Sebaran sentimen, kata teratas, dan WordCloud |

---

## Teknologi

| Komponen | Teknologi |
|---|---|
| Backend | Flask |
| Machine Learning | scikit-learn 1.7.2 (TfidfVectorizer, SVC) |
| Preprocessing | Sastrawi |
| Frontend | HTML, CSS, JavaScript |
| Eksperimen | Jupyter Notebook (.ipynb) |

---

## Dataset

- **Sumber:** [Kaggle - Indonesian Marketplace Product Reviews](https://www.kaggle.com/datasets/taqiyyaghazi/indonesian-marketplace-product-reviews)
- **Jumlah data:** 831 baris, menjadi 830 setelah 1 duplikat dihapus
- **Kolom:** `reviews` (teks) dan `label` (0 = negatif, 1 = positif)
- **Proporsi kelas:** 446 negatif dan 384 positif
- **Missing values:** 0

---

## Performa Model

Evaluasi pada 166 data uji (20% data, pembagian berstrata, `random_state=42`).

| Metrik | Nilai |
|---|---|
| Algoritma | SVM kernel RBF (C = 10, gamma = scale) |
| Accuracy | 92,77% |
| Precision / Recall Negatif | 88,89% / 98,88% |
| Precision / Recall Positif | 98,51% / 85,71% |
| F1-Score Negatif / Positif | 93,62% / 91,67% |
| Split Data | 664 latih / 166 uji |

| Kernel | F1 validasi silang | Akurasi uji |
|---|---|---|
| Linear | 0,933 | 93,37% |
| RBF | 0,938 | 92,77% |

Kernel RBF dipilih dari skor validasi silang 5 lipatan. Di data uji, Linear unggul satu ulasan, jadi selisih keduanya sangat kecil.

> **Catatan:** model masih sering keliru pada kalimat campuran dan belum selalu memahami negasi, misalnya "bahannya tidak bagus" masih ditebak positif.

---

## Instalasi Lokal

```bash
git clone https://github.com/Alnazh/TA-13-analisis-sentimen-ulasan-svm.git
cd TA-13-analisis-sentimen-ulasan-svm

python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux / macOS

pip install -r requirements.txt
flask --app app run
```

Buka browser di `http://127.0.0.1:5000`

---

## Struktur Project

```
ta-13-analisis-sentimen-ulasan-svm/
├── app.py                        # Route Flask dan prediksi
├── preprocess.py                 # Tahapan pembersihan teks
├── build_stats.py                # Membuat data grafik dan WordCloud
├── analisis_sentimen_svm.ipynb   # Eksperimen, tuning, dan evaluasi
├── model_svm.joblib              # Model tersimpan
├── requirements.txt
├── Procfile
├── data/
│   └── reviews.csv
├── templates/
│   └── index.html
└── static/
    ├── style.css
    ├── script.js
    ├── stats.json
    ├── fonts/
    └── img/
```

---

## Notebook

Alurnya: **Load Data → Preprocessing → Split → TF-IDF → Tuning SVM → Evaluasi → WordCloud → Simpan Model**.

```bash
jupyter notebook analisis_sentimen_svm.ipynb
```

Menjalankan semua sel akan menyimpan ulang `model_svm.joblib`.
