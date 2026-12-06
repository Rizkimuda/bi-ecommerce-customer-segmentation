# BI Dashboard — Segmentasi Pelanggan E-Commerce (K-Means++)

Dashboard Business Intelligence interaktif berbasis **Streamlit** untuk menganalisis segmentasi pelanggan e-commerce menggunakan algoritma **K-Means++** (`K = 3`). Aplikasi ini menyajikan ringkasan KPI bisnis, performa multi-kanal, evaluasi klaster, profil segmen pelanggan, serta simulator prediksi segmen secara langsung.

---

## Fitur Utama

1. **Onboarding Pop-Up Interaktif (`@st.dialog`)**
   - Panduan multi-langkah (4 tahap) berukuran penuh di tengah layar yang muncul otomatis saat aplikasi pertama kali dibuka.
   - Dilengkapi indikator progres, tombol navigasi **Back**, **Next** / **Mulai Eksplorasi**, serta tombol **Panduan** di header untuk membuka ulang kapan saja.
2. **Dual Theme: Dark Mode (Default Hitam-Oren) & Light Mode**
   - Tema bawaan menggunakan latar dark charcoal (`#0a0b0f`) dengan aksen oren (`#FF6B00`), sesuai konfigurasi `.streamlit/config.toml`.
   - Toggle tema dinamis di header kanan atas untuk beralih ke **Light Mode** (`#FFFFFF` / `#F8FAFC` dengan aksen oren `#EA580C`) sekaligus menyesuaikan seluruh grafik Plotly (`plotly_dark` / `plotly_white`).
3. **4 Halaman Analitik Terstruktur**
   - **Overview & Multi-Kanal**: 4 kartu KPI utama, grafik interaktif distribusi segmen/status order, kartu *Top Revenue Segment*, proporsi kontribusi segmen, performa kanal (Tablet, Mobile, Desktop), dan tabel eksplorasi pelanggan dengan pencarian ID serta filter segmen & kanal.
   - **Evaluasi K-Means++**: Kurva 4 metrik evaluasi (`K = 2..10`), tabel metrik evaluasi, Heatmap Centroid Klaster (Z-Score), dan Snake Plot.
   - **Profil 3 Segmen**: Filter segmen, tabel nilai rata-rata asli 7 fitur, grafik perbandingan per fitur, dan pratinjau 50 baris pertama data pelanggan.
   - **Strategi & Simulasi**: Rekomendasi strategi retensi untuk masing-masing segmen serta simulator interaktif untuk memprediksi segmen terdekat berdasarkan input *Monetary*, *Discount Applied*, *Profit Margin*, dan *Delivery Latency*.
4. **Dukungan Dataset Otomatis & Unggah CSV**
   - Otomatis membaca `customer_segments.csv` (487.951 pelanggan unik) atau file CSV lain melalui *file uploader* di sidebar.

---

## Struktur Proyek

```text
bi-ecommerce-customer-segmentation/
├── .streamlit/
│   └── config.toml              # Konfigurasi tema bawaan Streamlit (Dark Mode + Oren)
├── app.py                       # Aplikasi utama dashboard Streamlit
├── customer_segments.csv        # Dataset hasil segmentasi pelanggan (487.951 baris)
├── requirements.txt             # Daftar dependensi Python
├── DOKUMENTASI_PENDUKUNG.md     # Dokumentasi teknis, diagram alur, dan tabel atribut
└── README.md                    # Dokumentasi utama proyek
```

---

## Ringkasan Data & Hasil Klastering

- **Transaksi Awal**: `1,000,123` transaksi (62 kolom, periode 2024–2026)
- **Transaksi Bersih**: `489,897` transaksi (`49.0%`)
- **Pelanggan Unik**: `487,951` pelanggan
- **Total Revenue Bersih**: `$26,245,725` (`$26.25M`) pada 3 kanal (Tablet, Mobile, Desktop)
- **Model Optimal**: K-Means++ dengan `K = 3` (Silhouette Score `0.1449` pada rentang bisnis `K = 3–6`)

| Segmen | Cluster | Jumlah Pelanggan | Proporsi Pelanggan | Revenue Share | Avg Monetary |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Champions (High-Value)** | `1` | 165,950 | 34.01% | 62.16% | `$98.31` |
| **At-Risk / Hibernating** | `2` | 161,274 | 33.05% | 19.05% | `$31.00` |
| **Potential / Need Attention** | `0` | 160,727 | 32.94% | 18.79% | `$30.69` |

---

## Cara Menjalankan di Lokal

### Prasyarat
- Python `3.10+`
- `pip`

### Langkah Instalasi & Menjalankan Server

```powershell
# 1. Masuk ke direktori proyek
cd d:\USU\bi-ecommerce-customer-segmentation

# 2. (Opsional, disarankan) Buat dan aktifkan virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1

# 3. Install seluruh dependensi
pip install -r requirements.txt

# 4. Jalankan dashboard Streamlit
streamlit run app.py
```

Setelah server aktif, buka browser pada alamat yang ditampilkan di terminal (umumnya `http://localhost:8501`).

---

## Teknologi yang Digunakan

- **Streamlit** (`>=1.36.0`) — Framework antarmuka web interaktif (`@st.dialog`, `:material/...:`)
- **Pandas & NumPy** — Pengolahan dan agregasi data tabular
- **Plotly** (`>=5.18.0`) — Visualisasi grafik interaktif adaptif Dark/Light Mode
- **Scikit-Learn** (`>=1.3.0`) — Pendukung pipeline pemodelan klastering

---

## Dokumentasi Pendukung

Detail teknis lengkap mengenai diagram alur sistem, kamus atribut `customer_segments.csv`, tabel evaluasi `K = 2..10`, Z-Score centroid, serta arsitektur implementasi tersedia pada file [DOKUMENTASI_PENDUKUNG.md](DOKUMENTASI_PENDUKUNG.md).
