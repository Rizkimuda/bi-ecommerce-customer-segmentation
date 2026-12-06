# Dokumentasi Pendukung

Dokumen ini berisi rincian teknis, diagram alur sistem, tabel atribut dataset, hasil evaluasi klastering K-Means++, serta detail implementasi dashboard pada repository `bi-ecommerce-customer-segmentation`.

---

## 1. Diagram Alur Sistem (Workflow & Arsitektur)

```mermaid
flowchart TD
    A["Data Transaksi Awal (1,000,123 baris, 62 kolom)"] --> B["Pembersihan & Agregasi Pelanggan (489,897 transaksi -> 487,951 pelanggan unik)"]
    B --> C["Ekstraksi 7 Fitur Perilaku + Standardisasi Z-Score"]
    C --> D["Evaluasi K-Means++ (K = 2 s.d. 10 pada sampel 20,000 pelanggan)"]
    D --> E["Pemilihan Model Optimal K = 3 (Silhouette = 0.1449)"]
    E --> F["Ekspor Dataset customer_segments.csv"]
    F --> G["Dashboard Streamlit (app.py)"]
    G --> H1["Onboarding Modal (@st.dialog, 4 Langkah)"]
    G --> H2["Halaman 1: Overview & Multi-Kanal"]
    G --> H3["Halaman 2: Evaluasi K-Means++"]
    G --> H4["Halaman 3: Profil 3 Segmen"]
    G --> H5["Halaman 4: Strategi & Simulasi Prediksi"]
```

---

## 2. Tabel Atribut Dataset (`customer_segments.csv`)

Dataset `customer_segments.csv` terdiri dari **12 kolom** yang merepresentasikan profil perilaku per pelanggan unik:

| No | Nama Atribut | Tipe Data | Deskripsi | Contoh Nilai |
| :---: | :--- | :---: | :--- | :--- |
| 1 | `customer_id` | String | Pengidentifikasi unik pelanggan | `CUS-0000E` |
| 2 | `Recency` | Integer / Float | Jumlah hari sejak transaksi terakhir pelanggan | `478` |
| 3 | `Frequency` | Integer / Float | Frekuensi transaksi bersih pelanggan | `1` |
| 4 | `Monetary` | Float | Total nilai belanja pelanggan dalam USD ($) | `6.82` |
| 5 | `discount_applied` | Float | Rata-rata proporsi diskon yang digunakan (`0` – `0.5`) | `0.05` |
| 6 | `profit_margin` | Float | Rata-rata margin keuntungan transaksi (`0` – `1`) | `0.4079` |
| 7 | `delivery_latency` | Float | Rata-rata waktu pengiriman dalam hari | `14.0` |
| 8 | `customer_rating` | Float | Rata-rata penilaian/rating dari pelanggan (`1.0` – `5.0`) | `5.0` |
| 9 | `n_channels` | Integer | Jumlah kanal perangkat berbeda yang digunakan pelanggan | `1` |
| 10 | `main_channel` | String | Kanal perangkat utama pelanggan (`Tablet`, `Mobile`, `Desktop`) | `Tablet` |
| 11 | `cluster` | Integer | Label klaster numerik hasil K-Means++ (`0`, `1`, `2`) | `2` |
| 12 | `segment` | String | Nama segmen bisnis hasil pemetaan klaster | `At-Risk / Hibernating` |

> **Catatan Fitur Pemodelan**: 7 fitur yang digunakan dalam klastering K-Means++ adalah `Recency`, `Frequency`, `Monetary`, `discount_applied`, `profit_margin`, `delivery_latency`, dan `customer_rating`.

---

## 3. Hasil Evaluasi K-Means++ (`K = 2` s.d. `10`)

Evaluasi dilakukan pada sampel **20,000 pelanggan** menggunakan empat metrik validasi klaster:

| K | Inertia (Elbow) | Silhouette Score | Davies-Bouldin Index | Calinski-Harabasz Index |
| :---: | :---: | :---: | :---: | :---: |
| 2 | 2,346,239.31 | 0.18 | 1.96 | 4,912.72 |
| **3** | **2,109,997.26** | **0.14** *(0.1449)* | **2.02** | **3,866.30** |
| 4 | 1,951,456.41 | 0.13 | 1.86 | 3,332.58 |
| 5 | 1,819,070.56 | 0.13 | 1.95 | 3,033.06 |
| 6 | 1,711,520.76 | 0.13 | 1.93 | 2,834.39 |
| 7 | 1,627,561.23 | 0.13 | 1.74 | 2,664.42 |
| 8 | 1,541,415.22 | 0.14 | 1.64 | 2,541.90 |
| 9 | 1,474,958.14 | 0.14 | 1.53 | 2,447.87 |
| 10 | 1,422,907.34 | 0.14 | 1.59 | 2,333.11 |

Pada rentang bisnis yang mudah diinterpretasikan (`K = 3–6`), **`K = 3`** dipilih karena menghasilkan Silhouette Score tertinggi (`0.1449`) dan membagi pelanggan ke dalam 3 segmen yang seimbang serta dapat ditindaklanjuti secara operasional.

---

## 4. Profil Nilai Asli & Centroid Z-Score (K = 3)

### A. Nilai Rata-Rata Asli per Segmen

| Segmen | Pelanggan | Revenue Share | Recency | Frequency | Monetary | Discount | Margin | Latency | Rating |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Champions (High-Value)** | 165,950 (34.01%) | 62.16% | 363.30 | 1.01 | `$98.31` | 0.19 | 0.29 | 7.50 | 3.00 |
| **Potential / Need Attention** | 160,727 (32.94%) | 18.79% | 365.41 | 1.00 | `$30.69` | 0.09 | 0.41 | 7.50 | 3.00 |
| **At-Risk / Hibernating** | 161,274 (33.05%) | 19.05% | 367.42 | 1.00 | `$31.00` | 0.09 | 0.41 | 7.50 | 3.00 |

### B. Centroid Z-Score (Standardized)

| Segmen | Recency | Frequency | Monetary | Discount | Margin | Latency | Rating |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Champions (High-Value)** | -0.01 | 0.00 | **+0.77** | **+1.04** | -0.73 | 0.00 | 0.00 |
| **Potential / Need Attention** | 0.00 | 0.00 | -0.40 | -0.54 | **+0.38** | **-0.90** | 0.00 |
| **At-Risk / Hibernating** | +0.01 | 0.00 | -0.39 | -0.53 | **+0.38** | **+0.90** | 0.00 |

---

## 5. Performa Multi-Kanal (2024–2026)

| Kanal (`device_type`) | Total Revenue | Jumlah Order | Average Order Value (AOV) | Share (%) |
| :--- | :---: | :---: | :---: | :---: |
| **Tablet** | `$8,785,589.70` | 163,854 | `$53.62` | 33.5% |
| **Mobile** | `$8,743,871.40` | 162,928 | `$53.67` | 33.3% |
| **Desktop** | `$8,716,263.90` | 163,115 | `$53.44` | 33.2% |

---

## 6. Detail Implementasi Teknis Dashboard (`app.py`)

1. **Manajemen Tema Dinamis (Dark Default Hitam-Oren + Light Mode)**:
   - `.streamlit/config.toml` menetapkan tema bawaan `base = "dark"` dengan `primaryColor = "#f97316"`, `backgroundColor = "#0a0b0f"`, dan `secondaryBackgroundColor = "#111319"`.
   - State `st.session_state.theme_mode` (`"dark"` secara default) mengontrol injeksi CSS variables (`THEME_VARS`) serta dictionary konfigurasi warna `T` untuk seluruh komponen HTML kustom dan grafik Plotly (`style_plotly_theme()`).
   - Tombol toggle di header kanan atas (`:material/light_mode:` / `:material/dark_mode:`) memungkinkan perpindahan tema secara instan tanpa memuat ulang data CSV (`@st.cache_data`).
2. **Onboarding Pop-Up (`show_onboarding_dialog`)**:
   - Diimplementasikan menggunakan `@st.dialog("Panduan Dashboard Segmentasi Pelanggan", width="large")` dan di-styling via CSS (`width: 94vw`, `max-width: 1360px`, `min-height: 84vh`) dengan font **Plus Jakarta Sans**.
   - Menggunakan state `st.session_state.show_onboarding` (diatur ke `False` saat dialog dibuka agar tidak muncul ulang saat interaksi filter atau penutupan lewat tombol `X`) dan `st.session_state.onboarding_step` untuk navigasi 4 langkah (**Back**, **Next**, **Mulai Eksplorasi**).
   - Dapat dipanggil kembali kapan saja melalui tombol **Panduan** (`:material/help_outline:`) di header.
3. **Simulasi Prediksi Segmen**:
   - Menghitung jarak Euclidean ternormalisasi terhadap profil 3 centroid berdasarkan 4 parameter input (`Monetary`, `discount_applied`, `profit_margin`, dan `delivery_latency`) lalu menampilkan segmen terdekat beserta nilai jarak centroid.
4. **Ikon Vektor Bersih**:
   - Seluruh UI menggunakan ikon Material Streamlit (`:material/...:`) pada widget interaktif dan inline SVG (`SVG_ICONS`) pada komponen HTML kustom tanpa karakter emoji.

---

## 7. Tangkapan Layar Verifikasi Visual

Seluruh tangkapan layar berikut telah disertakan pada direktori `docs/screenshots/`:

- [x] **Tangkapan Layar 1 — Onboarding Pop-Up (Langkah 1–4) dalam Dark Mode (Default)**:
  - Langkah 1: [01_onboarding_step1.jpg](docs/screenshots/01_onboarding_step1.jpg)
  - Langkah 2: [01_onboarding_step2.jpg](docs/screenshots/01_onboarding_step2.jpg)
  - Langkah 3: [01_onboarding_step3.jpg](docs/screenshots/01_onboarding_step3.jpg)
  - Langkah 4: [01_onboarding_step4.jpg](docs/screenshots/01_onboarding_step4.jpg)
- [x] **Tangkapan Layar 2 — Halaman *Overview & Multi-Kanal* dalam Dark Mode (Hitam-Oren)**:
  - [02_overview_dark.jpg](docs/screenshots/02_overview_dark.jpg)
- [x] **Tangkapan Layar 3 — Halaman *Overview & Multi-Kanal* setelah beralih ke Light Mode (Putih-Oren)**:
  - [03_overview_light.jpg](docs/screenshots/03_overview_light.jpg)
- [x] **Tangkapan Layar 4 — Halaman *Evaluasi K-Means++* (4 Grafik Metrik, Heatmap Z-Score, dan Snake Plot)**:
  - 4 Grafik Metrik Evaluasi (`K = 2..10`): [04_evaluasi_metrik.jpg](docs/screenshots/04_evaluasi_metrik.jpg)
  - Heatmap Centroid Klaster (Z-Score): [04_evaluasi_heatmap.jpg](docs/screenshots/04_evaluasi_heatmap.jpg)
  - Snake Plot Karakteristik Klaster: [04_evaluasi_snakeplot.jpg](docs/screenshots/04_evaluasi_snakeplot.jpg)
- [x] **Tangkapan Layar 5 — Halaman *Strategi & Simulasi***:
  - [05_strategi_simulasi.jpg](docs/screenshots/05_strategi_simulasi.jpg)

### Galeri Pratinjau

#### Onboarding Pop-Up (Langkah 1–4)
![Onboarding Langkah 1](docs/screenshots/01_onboarding_step1.jpg)
![Onboarding Langkah 2](docs/screenshots/01_onboarding_step2.jpg)
![Onboarding Langkah 3](docs/screenshots/01_onboarding_step3.jpg)
![Onboarding Langkah 4](docs/screenshots/01_onboarding_step4.jpg)

#### Overview & Multi-Kanal (Dark Mode & Light Mode)
![Overview Dark Mode](docs/screenshots/02_overview_dark.jpg)
![Overview Light Mode](docs/screenshots/03_overview_light.jpg)

#### Evaluasi K-Means++
![Evaluasi 4 Metrik](docs/screenshots/04_evaluasi_metrik.jpg)
![Heatmap Centroid](docs/screenshots/04_evaluasi_heatmap.jpg)
![Snake Plot](docs/screenshots/04_evaluasi_snakeplot.jpg)

#### Strategi & Simulasi
![Strategi dan Simulasi](docs/screenshots/05_strategi_simulasi.jpg)
