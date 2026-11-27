import os
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ==========================================
# 1. PAGE CONFIG & CUSTOM STYLING
# ==========================================
st.set_page_config(
    page_title="BI Dashboard — Segmentasi Pelanggan E-Commerce",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .metric-card {
        background-color: #f8f9fa;
        border-left: 4px solid #1f77b4;
        padding: 14px 18px;
        border-radius: 8px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.08);
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 8px 18px;
        border-radius: 6px 6px 0 0;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. DATA FROM COLAB & PPT PLAN
# ==========================================
@st.cache_data
def load_colab_results():
    """Memuat hasil agregasi dan evaluasi model dari notebook Colab."""
    # Tabel Evaluasi K = 2..10 (Tahap 8 Colab)
    k_eval = pd.DataFrame({
        "k": [2, 3, 4, 5, 6, 7, 8, 9, 10],
        "inertia": [2346239.31, 2109997.26, 1951456.41, 1819070.56, 1711520.76, 1627561.23, 1541415.22, 1474958.14, 1422907.34],
        "silhouette": [0.18, 0.14, 0.13, 0.13, 0.13, 0.13, 0.14, 0.14, 0.14],
        "davies_bouldin": [1.96, 2.02, 1.86, 1.95, 1.93, 1.74, 1.64, 1.53, 1.59],
        "calinski_harabasz": [4912.72, 3866.30, 3332.58, 3033.06, 2834.39, 2664.42, 2541.90, 2447.87, 2333.11],
    })

    # Profil Klaster Final K = 3 (Tahap 11 Colab)
    segment_profile = pd.DataFrame({
        "cluster": [0, 1, 2],
        "segment": ["Potential / Need Attention", "Champions (High-Value)", "At-Risk / Hibernating"],
        "n_customers": [160727, 165950, 161274],
        "pct_customers": [32.94, 34.01, 33.05],
        "revenue_share_pct": [18.79, 62.16, 19.05],
        "Recency": [365.41, 363.30, 367.42],
        "Frequency": [1.00, 1.01, 1.00],
        "Monetary": [30.69, 98.31, 31.00],
        "discount_applied": [0.09, 0.19, 0.09],
        "profit_margin": [0.41, 0.29, 0.41],
        "delivery_latency": [7.50, 7.50, 7.50],
        "customer_rating": [3.00, 3.00, 3.00],
    })

    # Centroid Terstandardisasi (Z-score) per Klaster (Tahap 10 Colab)
    centroid_std = pd.DataFrame({
        "cluster": [0, 1, 2],
        "segment": ["Potential / Need Attention", "Champions (High-Value)", "At-Risk / Hibernating"],
        "Recency": [0.00, -0.01, 0.01],
        "Frequency": [0.00, 0.00, 0.00],
        "Monetary": [-0.40, 0.77, -0.39],
        "discount_applied": [-0.54, 1.04, -0.53],
        "profit_margin": [0.38, -0.73, 0.38],
        "delivery_latency": [-0.90, -0.00, 0.90],
        "customer_rating": [-0.00, 0.00, 0.00],
    })

    # Kontribusi Revenue per Channel / Device Type (Tahap 5 Colab)
    channel_df = pd.DataFrame({
        "device_type": ["Tablet", "Mobile", "Desktop"],
        "revenue": [8785589.70, 8743871.40, 8716263.90],
        "orders": [163854, 162928, 163115],
        "avg_order_value": [53.62, 53.67, 53.44],
        "share_pct": [33.5, 33.3, 33.2],
    })

    # Distribusi Status Pesanan (Tahap 4 Colab)
    status_df = pd.DataFrame({
        "order_status": ["Completed", "Returned", "Pending", "Cancelled", "Processing"],
        "jumlah": [700232, 99879, 99748, 50163, 50101],
    })

    return k_eval, segment_profile, centroid_std, channel_df, status_df


k_eval, segment_profile, centroid_std, channel_df, status_df = load_colab_results()

FEATURES = [
    "Recency", "Frequency", "Monetary",
    "discount_applied", "profit_margin",
    "delivery_latency", "customer_rating"
]

SEGMENT_COLORS = {
    "Champions (High-Value)": "#2ecc71",
    "Potential / Need Attention": "#3498db",
    "At-Risk / Hibernating": "#e74c3c",
}

# ==========================================
# 3. SIDEBAR
# ==========================================
with st.sidebar:
    st.title("📊 BI E-Commerce")
    st.caption("Segmentasi Pelanggan K-Means++ (2024–2026)")
    st.markdown("---")

    st.subheader("📌 Ringkasan Dataset")
    st.markdown("""
    - **Dataset:** Global E-Commerce (1M+ Records)
    - **Total Baris Awal:** `1,000,123` baris × `62` kolom
    - **Baris Bersih (Completed):** `489,897` (49.0%)
    - **Pelanggan Unik:** `487,951`
    - **Rentang Tanggal:** `2024-02-03` s.d. `2026-02-02`
    - **Algoritma:** K-Means++ (`K = 3`, `n_init = 20`)
    """)

    st.markdown("---")
    st.subheader("📂 Data Pelanggan (`customer_segments.csv`)")
    default_csv_local = os.path.join(os.path.dirname(__file__), "customer_segments.csv")
    fallback_csv = r"D:\Downloads\customer_segments.csv"

    uploaded_file = st.file_uploader(
        "Unggah CSV lain (opsional, menggantikan data default)",
        type=["csv"],
        help="Secara default dashboard otomatis memuat customer_segments.csv."
    )
    if uploaded_file is not None:
        user_df = pd.read_csv(uploaded_file)
        st.success(f"Berhasil memuat {len(user_df):,} baris dari file unggahan!")
    elif os.path.exists(default_csv_local):
        user_df = pd.read_csv(default_csv_local)
        st.success(f"Otomatis memuat `customer_segments.csv` ({len(user_df):,} baris)")
    elif os.path.exists(fallback_csv):
        user_df = pd.read_csv(fallback_csv)
        st.success(f"Otomatis memuat `D:\\Downloads\\customer_segments.csv` ({len(user_df):,} baris)")
    else:
        user_df = None

    st.markdown("---")
    st.caption("Dibuat berdasarkan rencana PPT & analisis Google Colab.")

# ==========================================
# 4. HEADER & KPI CARDS
# ==========================================
st.title("🛒 Dashboard Business Intelligence: Segmentasi Perilaku Pelanggan E-Commerce")
st.markdown(
    "Pemodelan **K-Means++ Clustering** berbasis **7 Fitur** (RFM, Sensitivitas Diskon, "
    "Margin Laba, Latensi Pengiriman, dan Rating Pelanggan) untuk strategi promosi & retensi yang presisi."
)

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Total Transaksi Awal", "1,000,123", "62 Kolom")
col2.metric("Transaksi Bersih", "489,897", "49.0% Completed")
col3.metric("Pelanggan Unik", "487,951", "2024–2026")
col4.metric("Klaster Optimal (K)", "3 Segmen", "Silhouette: 0.1449")
col5.metric("Total Revenue Bersih", "$26.25M", "3 Kanal Belanja")

st.markdown("---")

# ==========================================
# 5. MAIN TABS
# ==========================================
tab1, tab2, tab3, tab4 = st.tabs([
    "📈 Overview & Multi-Kanal",
    "🤖 Evaluasi K-Means++",
    "👥 Profil 3 Segmen (7 Fitur)",
    "🎯 Strategi Bisnis & Simulasi"
])

# ------------------------------------------
# TAB 1: OVERVIEW & MULTI-KANAL
# ------------------------------------------
with tab1:
    st.subheader("Ringkasan Eksekutif & Performa Kanal Belanja")

    c1, c2 = st.columns(2)
    with c1:
        fig_seg = px.pie(
            segment_profile,
            names="segment",
            values="n_customers",
            color="segment",
            color_discrete_map=SEGMENT_COLORS,
            hole=0.45,
            title="Proporsi Jumlah Pelanggan per Segmen"
        )
        fig_seg.update_traces(textposition="inside", textinfo="percent+label")
        st.plotly_chart(fig_seg, use_container_width=True)

    with c2:
        fig_rev = px.bar(
            segment_profile.sort_values("revenue_share_pct", ascending=True),
            x="revenue_share_pct",
            y="segment",
            orientation="h",
            color="segment",
            color_discrete_map=SEGMENT_COLORS,
            text="revenue_share_pct",
            title="Kontribusi Revenue per Segmen (%)"
        )
        fig_rev.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
        fig_rev.update_layout(showlegend=False, xaxis_title="Revenue Share (%)", yaxis_title="")
        st.plotly_chart(fig_rev, use_container_width=True)

    st.info(
        "💡 **Insight Utama:** Segmen **Champions (High-Value)** hanya berjumlah **34.01%** dari total pelanggan, "
        "namun menyumbang **62.16%** dari total revenue! Rata-rata belanja mereka ($98.31) lebih dari **3x lipat** "
        "segmen lainnya ($30.69 – $31.00)."
    )

    st.markdown("### Performa Multi-Kanal (`device_type`) & Status Pesanan")
    c3, c4 = st.columns(2)
    with c3:
        fig_ch = px.pie(
            channel_df,
            names="device_type",
            values="revenue",
            hole=0.4,
            title="Kontribusi Revenue per Device Type"
        )
        fig_ch.update_traces(textinfo="percent+label")
        st.plotly_chart(fig_ch, use_container_width=True)
        st.dataframe(
            channel_df.style.format({"revenue": "${:,.2f}", "orders": "{:,}", "avg_order_value": "${:.2f}", "share_pct": "{:.1f}%"}),
            use_container_width=True,
            hide_index=True
        )

    with c4:
        fig_st = px.bar(
            status_df,
            x="order_status",
            y="jumlah",
            color="order_status",
            text="jumlah",
            title="Distribusi Status Pesanan (Sebelum Filter Completed)"
        )
        fig_st.update_traces(texttemplate="%{text:,}", textposition="outside")
        fig_st.update_layout(showlegend=False, xaxis_title="Status Pesanan", yaxis_title="Jumlah")
        st.plotly_chart(fig_st, use_container_width=True)

# ------------------------------------------
# TAB 2: EVALUASI K-MEANS++
# ------------------------------------------
with tab2:
    st.subheader("Penentuan Jumlah Klaster Optimal (K = 2 s.d. 10)")
    st.markdown(
        "Evaluasi dilakukan pada sampel **20,000 pelanggan** menggunakan 4 metrik: "
        "**Elbow (Inertia)**, **Silhouette Score**, **Davies-Bouldin Index**, dan **Calinski-Harabasz Index**. "
        "Pada rentang bisnis yang mudah diinterpretasikan (`K = 3–6`), **K = 3** dipilih karena memiliki Silhouette Score tertinggi (**0.1449**)."
    )

    fig_eval = make_subplots(
        rows=2, cols=2,
        subplot_titles=(
            "Elbow Method (Inertia) ↓",
            "Silhouette Score ↑",
            "Davies-Bouldin Index ↓",
            "Calinski-Harabasz Index ↑"
        )
    )
    fig_eval.add_trace(go.Scatter(x=k_eval["k"], y=k_eval["inertia"], mode="lines+markers", name="Inertia"), row=1, col=1)
    fig_eval.add_trace(go.Scatter(x=k_eval["k"], y=k_eval["silhouette"], mode="lines+markers", name="Silhouette"), row=1, col=2)
    fig_eval.add_trace(go.Scatter(x=k_eval["k"], y=k_eval["davies_bouldin"], mode="lines+markers", name="Davies-Bouldin"), row=2, col=1)
    fig_eval.add_trace(go.Scatter(x=k_eval["k"], y=k_eval["calinski_harabasz"], mode="lines+markers", name="Calinski-Harabasz"), row=2, col=2)
    fig_eval.update_layout(height=520, showlegend=False)
    st.plotly_chart(fig_eval, use_container_width=True)

    with st.expander("📋 Lihat Tabel Metrik Evaluasi K = 2..10"):
        st.dataframe(k_eval, use_container_width=True, hide_index=True)

    st.markdown("### Profil Centroid Terstandardisasi (Z-Score) — Heatmap & Snake Plot")
    c_heat, c_snake = st.columns(2)

    with c_heat:
        z_matrix = centroid_std.set_index("segment")[FEATURES]
        fig_hm = px.imshow(
            z_matrix,
            text_auto=".2f",
            color_continuous_scale="RdYlGn",
            color_continuous_midpoint=0,
            aspect="auto",
            title="Heatmap Centroid Klaster (Z-Score)"
        )
        st.plotly_chart(fig_hm, use_container_width=True)

    with c_snake:
        snake_df = centroid_std.melt(id_vars=["cluster", "segment"], value_vars=FEATURES, var_name="Fitur", value_name="Z-Score")
        fig_snake = px.line(
            snake_df,
            x="Fitur",
            y="Z-Score",
            color="segment",
            markers=True,
            color_discrete_map=SEGMENT_COLORS,
            title="Snake Plot — Karakteristik Pembeda Klaster"
        )
        fig_snake.add_hline(y=0, line_dash="dash", line_color="gray")
        fig_snake.update_layout(xaxis_tickangle=-30)
        st.plotly_chart(fig_snake, use_container_width=True)

# ------------------------------------------
# TAB 3: PROFIL 3 SEGMEN (7 FITUR)
# ------------------------------------------
with tab3:
    st.subheader("Perbandingan Nilai Asli 7 Fitur per Segmen")

    selected_segments = st.multiselect(
        "Filter Segmen:",
        options=segment_profile["segment"].tolist(),
        default=segment_profile["segment"].tolist()
    )
    filtered_prof = segment_profile[segment_profile["segment"].isin(selected_segments)]

    st.dataframe(
        filtered_prof.style.format({
            "n_customers": "{:,}",
            "pct_customers": "{:.2f}%",
            "revenue_share_pct": "{:.2f}%",
            "Recency": "{:.2f}",
            "Frequency": "{:.2f}",
            "Monetary": "${:.2f}",
            "discount_applied": "{:.2f}",
            "profit_margin": "{:.2f}",
            "delivery_latency": "{:.2f}",
            "customer_rating": "{:.2f}",
        }),
        use_container_width=True,
        hide_index=True
    )

    feat_choice = st.selectbox("Pilih Fitur untuk Perbandingan Visual:", FEATURES, index=2)
    fig_feat = px.bar(
        filtered_prof,
        x="segment",
        y=feat_choice,
        color="segment",
        color_discrete_map=SEGMENT_COLORS,
        text=feat_choice,
        title=f"Rata-rata {feat_choice} per Segmen"
    )
    fig_feat.update_traces(texttemplate="%{text:.2f}", textposition="outside")
    fig_feat.update_layout(showlegend=False, xaxis_title="", yaxis_title=feat_choice)
    st.plotly_chart(fig_feat, use_container_width=True)

    if user_df is not None:
        st.markdown("### Preview Data Unggahan Anda")
        st.dataframe(user_df.head(50), use_container_width=True)

# ------------------------------------------
# TAB 4: STRATEGI BISNIS & SIMULASI
# ------------------------------------------
with tab4:
    st.subheader("Rekomendasi Strategi Retensi & Promosi Presisi")

    col_a, col_b, col_c = st.columns(3)
    with col_a:
        st.success("### 🏆 Champions (High-Value)")
        st.markdown("""
        - **Karakteristik:** Monetary tertinggi (`$98.31`), menyumbang **62.16% revenue**, sensitif diskon (`0.19`), margin lebih rendah (`0.29`).
        - **Strategi:**
          - Program **VIP / Loyalty Tier** dengan akses eksklusif produk baru.
          - **Bundling & Cross-selling** produk margin tinggi untuk menaikkan profitabilitas tanpa harus selalu memberi diskon besar.
          - Prioritas layanan pelanggan & pengiriman ekspres.
        """)

    with col_b:
        st.info("### 🌱 Potential / Need Attention")
        st.markdown("""
        - **Karakteristik:** Monetary sedang (`$30.69`), margin tinggi (`0.41`), latensi pengiriman lebih cepat (Z-score `-0.90`).
        - **Strategi:**
          - **Targeted Promo / Voucher** berbasis kategori untuk menaikkan *Frequency* dan *Monetary*.
          - Kampanye **re-engagement** via email/push notification dengan rekomendasi produk personal.
          - Manfaatkan margin tinggi (`0.41`) sebagai ruang untuk promo terukur.
        """)

    with col_c:
        st.error("### ⚠️ At-Risk / Hibernating")
        st.markdown("""
        - **Karakteristik:** Monetary rendah (`$31.00`), Recency paling lama (`367.42` hari), latensi pengiriman tinggi (Z-score `+0.90`).
        - **Strategi:**
          - **Win-back Campaign** dengan insentif *free shipping* atau diskon terbatas waktu.
          - **Evaluasi Logistik:** perbaiki SLA pengiriman karena keterlambatan berpotensi memicu churn.
          - Survei kepuasan singkat untuk mengidentifikasi kendala belanja.
        """)

    st.markdown("---")
    st.subheader("🧮 Simulasi Prediksi Segmen Pelanggan")
    st.caption("Masukkan metrik pelanggan untuk mengestimasi segmen terdekat berdasarkan profil centroid Colab.")

    s1, s2, s3, s4 = st.columns(4)
    in_monetary = s1.number_input("Monetary ($)", min_value=0.0, max_value=1000.0, value=95.0, step=5.0)
    in_discount = s2.slider("Discount Applied (0-1)", 0.0, 0.5, 0.18, 0.01)
    in_margin = s3.slider("Profit Margin (0-1)", 0.0, 1.0, 0.30, 0.01)
    in_latency = s4.number_input("Delivery Latency (hari)", min_value=1.0, max_value=30.0, value=7.5, step=0.5)

    # Klasifikasi sederhana berbasis jarak ke profil 3 klaster
    dists = {}
    for _, row in segment_profile.iterrows():
        d = (
            ((in_monetary - row["Monetary"]) / 61.53) ** 2
            + ((in_discount - row["discount_applied"]) / 0.06) ** 2
            + ((in_margin - row["profit_margin"]) / 0.11) ** 2
            + ((in_latency - row["delivery_latency"]) / 4.03) ** 2
        )
        dists[row["segment"]] = d

    pred_seg = min(dists, key=dists.get)
    st.success(f"**Hasil Prediksi Segmen:** `{pred_seg}`")
