import os
import html
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ==========================================
# 1. PAGE CONFIG & GLASSMORPHISM THEME CSS
# ==========================================
st.set_page_config(
    page_title="BI Dashboard — Segmentasi Pelanggan E-Commerce",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

GLASS_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg-base: #090a0f;
    --glass-bg: rgba(20, 22, 30, 0.66);
    --glass-bg-strong: rgba(26, 28, 38, 0.80);
    --glass-border: rgba(255, 255, 255, 0.08);
    --glass-highlight: rgba(255, 255, 255, 0.14);
    --accent-orange: #ff7a33;
    --accent-orange-deep: #f95715;
    --text-primary: #f8fafc;
    --text-secondary: #94a3b8;
    --text-muted: #64748b;
}

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* Main dark obsidian canvas with subtle ambient glow for glass refraction */
.stApp {
    background-color: #090a0f;
    background-image:
        radial-gradient(circle at 72% 18%, rgba(249, 115, 22, 0.10) 0%, rgba(249, 115, 22, 0.0) 42%),
        radial-gradient(circle at 18% 82%, rgba(56, 189, 248, 0.06) 0%, rgba(56, 189, 248, 0.0) 40%),
        radial-gradient(circle at 50% 50%, #0d0f17 0%, #08090d 100%);
    color: var(--text-primary);
}

/* Clean top header chrome */
header[data-testid="stHeader"] {
    background: transparent !important;
}

.block-container {
    padding-top: 1.4rem !important;
    padding-bottom: 2.2rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
    max-width: 1480px;
}

/* Frosted Glass Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, rgba(16, 18, 25, 0.90) 0%, rgba(11, 13, 18, 0.94) 100%) !important;
    backdrop-filter: blur(22px) !important;
    -webkit-backdrop-filter: blur(22px) !important;
    border-right: 1px solid rgba(255, 255, 255, 0.07) !important;
}

section[data-testid="stSidebar"] .block-container {
    padding-top: 1.2rem !important;
    padding-left: 1rem !important;
    padding-right: 1rem !important;
}

/* Glass Container Wrapper (for st.container(border=True)) */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg, rgba(24, 26, 36, 0.72), rgba(14, 16, 22, 0.58)) !important;
    backdrop-filter: blur(18px) !important;
    -webkit-backdrop-filter: blur(18px) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-top: 1px solid rgba(255, 255, 255, 0.13) !important;
    border-radius: 16px !important;
    box-shadow: 0 10px 32px rgba(0, 0, 0, 0.35) !important;
    padding: 18px 20px !important;
}

/* Sidebar Brand Header */
.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 11px;
    padding: 6px 4px 14px 4px;
    margin-bottom: 8px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.06);
}
.sidebar-logo {
    width: 34px;
    height: 34px;
    border-radius: 10px;
    background: linear-gradient(135deg, rgba(255, 122, 51, 0.25), rgba(255, 255, 255, 0.06));
    border: 1px solid rgba(255, 122, 51, 0.45);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 16px;
    box-shadow: 0 4px 16px rgba(249, 115, 22, 0.20);
}
.sidebar-brand-title {
    font-size: 15px;
    font-weight: 700;
    color: #f8fafc;
    line-height: 1.2;
}
.sidebar-brand-sub {
    font-size: 11px;
    color: #64748b;
    letter-spacing: 0.02em;
}
.sidebar-section-label {
    font-size: 10.5px;
    font-weight: 700;
    letter-spacing: 0.10em;
    color: #64748b;
    text-transform: uppercase;
    margin: 14px 0 6px 6px;
}

/* Sidebar Nav Buttons */
section[data-testid="stSidebar"] div.stButton > button {
    width: 100%;
    justify-content: flex-start !important;
    text-align: left !important;
    padding: 0.58rem 0.85rem !important;
    border-radius: 10px !important;
    font-size: 13.5px !important;
    font-weight: 500 !important;
    transition: all 0.18s ease !important;
    margin-bottom: 2px !important;
}
section[data-testid="stSidebar"] div.stButton > button[kind="secondary"] {
    background: transparent !important;
    border: 1px solid transparent !important;
    color: #94a3b8 !important;
    box-shadow: none !important;
}
section[data-testid="stSidebar"] div.stButton > button[kind="secondary"]:hover {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(255, 255, 255, 0.07) !important;
    color: #f8fafc !important;
}
section[data-testid="stSidebar"] div.stButton > button[kind="primary"] {
    background: linear-gradient(90deg, rgba(255, 255, 255, 0.11) 0%, rgba(255, 122, 51, 0.16) 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.14) !important;
    border-left: 3px solid #ff7a33 !important;
    color: #ffffff !important;
    font-weight: 600 !important;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.25) !important;
}

/* Global Buttons (Main Canvas) */
.stMain div.stButton > button[kind="primary"],
.stMain div.stDownloadButton > button[kind="primary"] {
    background: linear-gradient(135deg, #ff7a33 0%, #f95715 100%) !important;
    border: 1px solid rgba(255, 160, 100, 0.35) !important;
    color: #ffffff !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 13px !important;
    padding: 0.48rem 1rem !important;
    box-shadow: 0 4px 18px rgba(249, 115, 22, 0.32) !important;
    transition: all 0.2s ease !important;
}
.stMain div.stButton > button[kind="primary"]:hover {
    transform: translateY(-1px);
    box-shadow: 0 6px 22px rgba(249, 115, 22, 0.45) !important;
}
.stMain div.stButton > button[kind="secondary"],
.stMain div.stDownloadButton > button {
    background: rgba(255, 255, 255, 0.05) !important;
    backdrop-filter: blur(12px) !important;
    border: 1px solid rgba(255, 255, 255, 0.10) !important;
    color: #e2e8f0 !important;
    border-radius: 10px !important;
    font-weight: 500 !important;
    font-size: 13px !important;
    padding: 0.48rem 0.95rem !important;
    transition: all 0.18s ease !important;
}
.stMain div.stButton > button[kind="secondary"]:hover,
.stMain div.stDownloadButton > button:hover {
    background: rgba(255, 255, 255, 0.10) !important;
    border-color: rgba(255, 255, 255, 0.18) !important;
    color: #ffffff !important;
}

/* Custom Glass KPI Cards */
.kpi-card {
    background: linear-gradient(145deg, rgba(25, 27, 36, 0.72), rgba(15, 17, 23, 0.56));
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-top: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 15px;
    padding: 14px 16px;
    box-shadow: 0 8px 28px rgba(0, 0, 0, 0.32);
    transition: transform 0.2s ease, border-color 0.2s ease;
    overflow: hidden;
    min-width: 0;
    box-sizing: border-box;
    height: 100%;
}
.kpi-card:hover {
    transform: translateY(-2px);
    border-color: rgba(255, 122, 51, 0.30);
}
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(155px, 1fr));
    gap: 12px;
    width: 100%;
}
.kpi-label {
    font-size: clamp(11px, 0.9vw, 12px);
    font-weight: 500;
    color: #8b93a7;
    margin-bottom: 10px;
    letter-spacing: 0.01em;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}
.kpi-bottom {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 6px 8px;
}
.kpi-value {
    font-size: clamp(18px, 1.5vw, 24px);
    font-weight: 700;
    color: #f8fafc;
    font-variant-numeric: tabular-nums;
    letter-spacing: -0.02em;
    line-height: 1.1;
}
.kpi-pill {
    font-size: 11px;
    font-weight: 600;
    padding: 4px 9px;
    border-radius: 999px;
    white-space: nowrap;
}
.pill-orange {
    background: rgba(249, 115, 22, 0.14);
    color: #fb923c;
    border: 1px solid rgba(249, 115, 22, 0.28);
}
.pill-green {
    background: rgba(34, 197, 94, 0.14);
    color: #4ade80;
    border: 1px solid rgba(34, 197, 94, 0.26);
}
.pill-blue {
    background: rgba(56, 189, 248, 0.14);
    color: #38bdf8;
    border: 1px solid rgba(56, 189, 248, 0.26);
}
.pill-red {
    background: rgba(239, 68, 68, 0.14);
    color: #f87171;
    border: 1px solid rgba(239, 68, 68, 0.26);
}
.pill-slate {
    background: rgba(255, 255, 255, 0.06);
    color: #cbd5e1;
    border: 1px solid rgba(255, 255, 255, 0.12);
}

/* Metallic Hero Highlight Card (right column, inspired by Visa dark glass card) */
.hero-glass-card {
    background:
        radial-gradient(circle at 85% 18%, rgba(255, 122, 51, 0.22), transparent 52%),
        linear-gradient(135deg, rgba(42, 46, 58, 0.85) 0%, rgba(19, 21, 28, 0.92) 58%, rgba(13, 14, 19, 0.95) 100%);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-top: 1px solid rgba(255, 255, 255, 0.22);
    border-radius: 18px;
    padding: 20px 22px;
    box-shadow: 0 14px 36px rgba(0, 0, 0, 0.45);
    position: relative;
    overflow: hidden;
    margin-bottom: 14px;
}
.hero-chip {
    display: inline-block;
    width: 32px;
    height: 22px;
    border-radius: 5px;
    background: linear-gradient(135deg, rgba(255,255,255,0.35), rgba(255,255,255,0.10));
    border: 1px solid rgba(255,255,255,0.28);
}
.hero-tag {
    font-size: 10.5px;
    font-weight: 700;
    letter-spacing: 0.10em;
    text-transform: uppercase;
    color: #fb923c;
}
.hero-main-val {
    font-size: 28px;
    font-weight: 800;
    color: #ffffff;
    font-variant-numeric: tabular-nums;
    letter-spacing: -0.02em;
    margin: 6px 0 2px 0;
}
.hero-sub {
    font-size: 12.5px;
    color: #94a3b8;
}
.hero-footer {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    margin-top: 18px;
    padding-top: 12px;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
}

/* Segmented Bar (inspired by Smart Spending Limits) */
.seg-bar-wrap {
    display: flex;
    gap: 5px;
    height: 11px;
    width: 100%;
    margin: 12px 0 14px 0;
}
.seg-bar-part {
    height: 100%;
    border-radius: 4px;
}
.seg-legend-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px 12px;
    font-size: 12px;
    color: #cbd5e1;
}
.seg-legend-item {
    display: flex;
    align-items: center;
    gap: 7px;
}
.seg-dot {
    width: 9px;
    height: 9px;
    border-radius: 3px;
    flex-shrink: 0;
}

/* Channel List Rows (inspired by Bill & Payment list) */
.channel-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 11px 12px;
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.06);
    margin-bottom: 8px;
}
.channel-row:last-child {
    margin-bottom: 0;
}
.channel-left {
    display: flex;
    align-items: center;
    gap: 11px;
}
.channel-icon {
    width: 36px;
    height: 36px;
    border-radius: 10px;
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.10);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 16px;
}
.channel-name {
    font-size: 13.5px;
    font-weight: 600;
    color: #f8fafc;
}
.channel-meta {
    font-size: 11.5px;
    color: #64748b;
}
.channel-right {
    text-align: right;
}
.channel-rev {
    font-size: 13.5px;
    font-weight: 700;
    color: #f8fafc;
    font-variant-numeric: tabular-nums;
}

/* Custom Glass Data Table */
.glass-table-wrap {
    width: 100%;
    overflow-x: auto;
    margin-top: 8px;
}
.glass-table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0 6px;
    font-size: 13px;
}
.glass-table th {
    text-align: left;
    font-size: 11.5px;
    font-weight: 600;
    color: #64748b;
    padding: 6px 12px 8px 12px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.07);
    text-transform: uppercase;
    letter-spacing: 0.04em;
}
.glass-table td {
    padding: 11px 12px;
    background: rgba(255, 255, 255, 0.025);
    color: #e2e8f0;
    border-top: 1px solid rgba(255, 255, 255, 0.05);
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    font-variant-numeric: tabular-nums;
}
.glass-table td:first-child {
    border-left: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 10px 0 0 10px;
    font-weight: 600;
    color: #f8fafc;
}
.glass-table td:last-child {
    border-right: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 0 10px 10px 0;
}
.glass-table tr:hover td {
    background: rgba(255, 255, 255, 0.05);
}

/* Sidebar Bottom Highlight Card (inspired by Upgrade Pro! card) */
.sidebar-status-card {
    background:
        radial-gradient(circle at 15% 15%, rgba(255, 122, 51, 0.24), transparent 55%),
        linear-gradient(155deg, rgba(35, 26, 24, 0.86), rgba(18, 19, 25, 0.92));
    border: 1px solid rgba(255, 122, 51, 0.30);
    border-radius: 14px;
    padding: 14px 14px;
    margin-top: 14px;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
}
.sidebar-status-title {
    font-size: 13.5px;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 4px;
}
.sidebar-status-desc {
    font-size: 11.5px;
    color: #94a3b8;
    line-height: 1.45;
    margin-bottom: 10px;
}
.sidebar-status-badge {
    display: inline-block;
    background: linear-gradient(135deg, #ff7a33 0%, #f95715 100%);
    color: #ffffff;
    font-size: 11px;
    font-weight: 600;
    padding: 5px 11px;
    border-radius: 8px;
    box-shadow: 0 4px 14px rgba(249, 115, 22, 0.32);
}

/* Strategy Cards */
.strategy-card {
    background: linear-gradient(150deg, rgba(25, 27, 36, 0.78), rgba(14, 16, 22, 0.65));
    backdrop-filter: blur(18px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 16px;
    padding: 20px;
    height: 100%;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
}
.strategy-card.orange { border-top: 3px solid #ff7a33; }
.strategy-card.blue   { border-top: 3px solid #38bdf8; }
.strategy-card.red    { border-top: 3px solid #f87171; }
.strategy-title {
    font-size: 16px;
    font-weight: 700;
    color: #f8fafc;
    margin-bottom: 10px;
}
.strategy-text {
    font-size: 13px;
    color: #cbd5e1;
    line-height: 1.6;
}
.strategy-text ul {
    padding-left: 18px;
    margin: 8px 0 0 0;
}
.strategy-text li {
    margin-bottom: 6px;
}

/* Glass Alert / Insight Strip */
.insight-strip {
    background: linear-gradient(90deg, rgba(249, 115, 22, 0.12) 0%, rgba(255, 255, 255, 0.03) 100%);
    border: 1px solid rgba(249, 115, 22, 0.26);
    border-left: 3px solid #ff7a33;
    border-radius: 12px;
    padding: 13px 16px;
    font-size: 13.5px;
    color: #e2e8f0;
    line-height: 1.5;
    margin: 8px 0 4px 0;
}

/* Inputs, Selectboxes, Radio pills */
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
div[data-testid="stNumberInput"] > div > div {
    background-color: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid rgba(255, 255, 255, 0.10) !important;
    border-radius: 10px !important;
    color: #f8fafc !important;
}

div[data-testid="stSegmentedControl"] {
    background: rgba(255, 255, 255, 0.04);
    border-radius: 10px;
    padding: 3px;
}

/* File uploader dark glass */
section[data-testid="stFileUploaderDropzone"] {
    background: rgba(255, 255, 255, 0.03) !important;
    border: 1px dashed rgba(255, 255, 255, 0.16) !important;
    border-radius: 12px !important;
}

/* Clean Scrollbar */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(255, 255, 255, 0.14); border-radius: 999px; }
::-webkit-scrollbar-thumb:hover { background: rgba(255, 122, 51, 0.45); }
</style>
"""
st.markdown(GLASS_CSS, unsafe_allow_html=True)

# ==========================================
# 2. DATA FROM COLAB & CSV LOADER
# ==========================================
@st.cache_data
def load_colab_results():
    """Memuat hasil agregasi dan evaluasi model dari notebook Colab."""
    k_eval = pd.DataFrame({
        "k": [2, 3, 4, 5, 6, 7, 8, 9, 10],
        "inertia": [2346239.31, 2109997.26, 1951456.41, 1819070.56, 1711520.76, 1627561.23, 1541415.22, 1474958.14, 1422907.34],
        "silhouette": [0.18, 0.14, 0.13, 0.13, 0.13, 0.13, 0.14, 0.14, 0.14],
        "davies_bouldin": [1.96, 2.02, 1.86, 1.95, 1.93, 1.74, 1.64, 1.53, 1.59],
        "calinski_harabasz": [4912.72, 3866.30, 3332.58, 3033.06, 2834.39, 2664.42, 2541.90, 2447.87, 2333.11],
    })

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

    channel_df = pd.DataFrame({
        "device_type": ["Tablet", "Mobile", "Desktop"],
        "revenue": [8785589.70, 8743871.40, 8716263.90],
        "orders": [163854, 162928, 163115],
        "avg_order_value": [53.62, 53.67, 53.44],
        "share_pct": [33.5, 33.3, 33.2],
    })

    status_df = pd.DataFrame({
        "order_status": ["Completed", "Returned", "Pending", "Cancelled", "Processing"],
        "jumlah": [700232, 99879, 99748, 50163, 50101],
    })

    return k_eval, segment_profile, centroid_std, channel_df, status_df


@st.cache_data(show_spinner="Memuat data pelanggan...")
def load_csv_from_path(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


k_eval, segment_profile, centroid_std, channel_df, status_df = load_colab_results()

FEATURES = [
    "Recency", "Frequency", "Monetary",
    "discount_applied", "profit_margin",
    "delivery_latency", "customer_rating"
]

SEGMENT_COLORS = {
    "Champions (High-Value)": "#ff7a33",
    "Potential / Need Attention": "#38bdf8",
    "At-Risk / Hibernating": "#f87171",
}

SEGMENT_PILL_CLASS = {
    "Champions (High-Value)": "pill-green",
    "Potential / Need Attention": "pill-orange",
    "At-Risk / Hibernating": "pill-red",
}

SEGMENT_SHORT = {
    "Champions (High-Value)": "Champions",
    "Potential / Need Attention": "Potential",
    "At-Risk / Hibernating": "At-Risk",
}

# ==========================================
# 3. PLOTLY & UI HELPER FUNCTIONS
# ==========================================
def style_plotly_glass(fig, height=340, show_legend=True, x_title="", y_title=""):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", color="#94a3b8", size=12),
        title_font=dict(size=14, color="#f8fafc"),
        margin=dict(l=12, r=12, t=36, b=16),
        showlegend=show_legend,
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#cbd5e1", size=11.5),
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
        ),
        hoverlabel=dict(
            bgcolor="rgba(16, 18, 26, 0.94)",
            bordercolor="rgba(255, 122, 51, 0.4)",
            font=dict(color="#f8fafc", size=12),
        ),
    )
    if x_title:
        fig.update_xaxes(title_text=x_title)
    if y_title:
        fig.update_yaxes(title_text=y_title)

    fig.update_xaxes(
        showgrid=False,
        linecolor="rgba(255,255,255,0.08)",
        tickfont=dict(color="#94a3b8"),
        title_font=dict(color="#94a3b8", size=12),
    )
    fig.update_yaxes(
        gridcolor="rgba(255,255,255,0.06)",
        zerolinecolor="rgba(255,255,255,0.08)",
        tickfont=dict(color="#94a3b8"),
        title_font=dict(color="#94a3b8", size=12),
    )
    return fig


def render_kpi_card(label: str, value: str, badge: str, pill_cls: str = "pill-slate"):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{html.escape(label)}</div>
            <div class="kpi-bottom">
                <div class="kpi-value">{html.escape(value)}</div>
                <span class="kpi-pill {pill_cls}">{html.escape(badge)}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================
# 4. NAVIGATION STATE & SIDEBAR
# ==========================================
NAV_ITEMS = [
    ("overview", "🏠", "Overview & Multi-Kanal"),
    ("eval", "🤖", "Evaluasi K-Means++"),
    ("profile", "👥", "Profil 3 Segmen"),
    ("strategy", "🎯", "Strategi & Simulasi"),
]

if "active_page" not in st.session_state:
    st.session_state.active_page = "overview"

with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <div class="sidebar-logo">✦</div>
            <div>
                <div class="sidebar-brand-title">BI E-Commerce</div>
                <div class="sidebar-brand-sub">K-Means++ Analytics</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sidebar-section-label">Main</div>', unsafe_allow_html=True)
    for key, icon, label in NAV_ITEMS:
        is_active = st.session_state.active_page == key
        if st.button(
            f"{icon}  {label}",
            key=f"nav_{key}",
            type="primary" if is_active else "secondary",
            width="stretch",
        ):
            st.session_state.active_page = key
            st.rerun()

    st.markdown('<div class="sidebar-section-label">Dataset</div>', unsafe_allow_html=True)
    default_csv_local = os.path.join(os.path.dirname(__file__), "customer_segments.csv")
    fallback_csv = r"D:\Downloads\customer_segments.csv"

    uploaded_file = st.file_uploader(
        "Unggah CSV lain (opsional)",
        type=["csv"],
        help="Default otomatis memuat customer_segments.csv.",
    )
    if uploaded_file is not None:
        user_df = pd.read_csv(uploaded_file)
        data_source_label = f"Upload: {len(user_df):,} baris"
    elif os.path.exists(default_csv_local):
        user_df = load_csv_from_path(default_csv_local)
        data_source_label = f"customer_segments.csv ({len(user_df):,})"
    elif os.path.exists(fallback_csv):
        user_df = load_csv_from_path(fallback_csv)
        data_source_label = f"Downloads CSV ({len(user_df):,})"
    else:
        user_df = None
        data_source_label = "Ringkasan Colab"

    st.caption(f"● Aktif: `{data_source_label}`")

    st.markdown(
        """
        <div class="sidebar-status-card">
            <div class="sidebar-status-title">✦ Model Optimal: K = 3</div>
            <div class="sidebar-status-desc">
                1,000,123 transaksi awal · 487,951 pelanggan unik · 7 fitur perilaku (2024–2026).
            </div>
            <span class="sidebar-status-badge">Silhouette 0.1449</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ==========================================
# 5. TOP ACTION HEADER BAR
# ==========================================
page_titles = {
    "overview": ("Dashboard", "Segmentasi Pelanggan & Performa Multi-Kanal E-Commerce"),
    "eval": ("Evaluasi K-Means++", "Penentuan Jumlah Klaster Optimal (K = 2 s.d. 10) & Centroid Z-Score"),
    "profile": ("Profil 3 Segmen", "Perbandingan Nilai Asli 7 Fitur & Eksplorasi Data Pelanggan"),
    "strategy": ("Strategi & Simulasi", "Rekomendasi Retensi Presisi & Prediksi Segmen Pelanggan"),
}
cur_title, cur_sub = page_titles[st.session_state.active_page]

h_left, h_right = st.columns([0.62, 0.38])
with h_left:
    st.markdown(
        f"""
        <div style="margin-bottom: 6px;">
            <div style="font-size: 24px; font-weight: 700; color: #f8fafc; letter-spacing: -0.02em;">{cur_title}</div>
            <div style="font-size: 13px; color: #64748b; margin-top: 2px;">{cur_sub}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with h_right:
    b1, b2 = st.columns(2)
    with b1:
        st.download_button(
            "⬇ Export Profil CSV",
            data=segment_profile.to_csv(index=False).encode("utf-8"),
            file_name="segment_profile_k3.csv",
            mime="text/csv",
            width="stretch",
        )
    with b2:
        if st.button("✦ Simulasi Segmen", type="primary", width="stretch"):
            st.session_state.active_page = "strategy"
            st.rerun()

st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

# ==========================================
# 6. PAGE 1: OVERVIEW & MULTI-KANAL
# ==========================================
if st.session_state.active_page == "overview":
    main_col, right_col = st.columns([2.15, 1.0], gap="medium")

    with main_col:
        # Row 1: 4 Glass KPI Cards (responsive grid for sidebar open/closed)
        st.markdown(
            """
            <div class="kpi-grid">
                <div class="kpi-card">
                    <div class="kpi-label">Total Revenue Bersih</div>
                    <div class="kpi-bottom">
                        <div class="kpi-value">$26.25M</div>
                        <span class="kpi-pill pill-orange">3 Kanal</span>
                    </div>
                </div>
                <div class="kpi-card">
                    <div class="kpi-label">Pelanggan Unik</div>
                    <div class="kpi-bottom">
                        <div class="kpi-value">487,951</div>
                        <span class="kpi-pill pill-slate">2024–2026</span>
                    </div>
                </div>
                <div class="kpi-card">
                    <div class="kpi-label">Transaksi Bersih</div>
                    <div class="kpi-bottom">
                        <div class="kpi-value">489,897</div>
                        <span class="kpi-pill pill-green">49.0%</span>
                    </div>
                </div>
                <div class="kpi-card">
                    <div class="kpi-label">Transaksi Awal</div>
                    <div class="kpi-bottom">
                        <div class="kpi-value">1,000,123</div>
                        <span class="kpi-pill pill-blue">62 Kolom</span>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)

        # Row 2: Hero Glass Chart Card (inspired by Cash Flow card in image)
        with st.container(border=True):
            ch_top_l, ch_top_r = st.columns([0.52, 0.48])
            with ch_top_l:
                st.markdown(
                    """
                    <div style="font-size: 13px; color: #94a3b8; font-weight: 500;">Distribusi Performa Segmen</div>
                    <div style="font-size: 26px; font-weight: 700; color: #f8fafc; font-variant-numeric: tabular-nums; margin-top: 2px;">
                        $26,245,725 <span style="font-size: 12px; color: #fb923c; font-weight: 600;">· Champions 62.16%</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with ch_top_r:
                metric_mode = st.radio(
                    "Metrik Segmen",
                    ["Revenue (%)", "Pelanggan", "Monetary ($)", "Status Order"],
                    horizontal=True,
                    label_visibility="collapsed",
                )

            if metric_mode == "Status Order":
                df_plot = status_df.sort_values("jumlah", ascending=False).copy()
                colors = [
                    "#ff7a33" if s == "Completed" else "#2a2e3b"
                    for s in df_plot["order_status"]
                ]
                fig_hero = go.Figure(
                    go.Bar(
                        x=df_plot["order_status"],
                        y=df_plot["jumlah"],
                        marker=dict(color=colors, line=dict(color="rgba(255,255,255,0.08)", width=1)),
                        marker_cornerradius=10,
                        text=[f"{v:,}" for v in df_plot["jumlah"]],
                        textposition="outside",
                        textfont=dict(color="#e2e8f0", size=11.5),
                    )
                )
                style_plotly_glass(fig_hero, height=285, show_legend=False, y_title="Jumlah Order")
                fig_hero.update_yaxes(range=[0, df_plot["jumlah"].max() * 1.18])
            else:
                col_map = {
                    "Revenue (%)": ("revenue_share_pct", "%{y:.2f}%", "Revenue Share (%)"),
                    "Pelanggan": ("n_customers", "%{y:,}", "Jumlah Pelanggan"),
                    "Monetary ($)": ("Monetary", "$%{y:.2f}", "Rata-rata Monetary ($)"),
                }
                y_col, fmt, y_lbl = col_map[metric_mode]
                df_plot = segment_profile.sort_values(y_col, ascending=True).copy()
                colors = [
                    "#ff7a33" if seg == "Champions (High-Value)" else "#2a2e3b"
                    for seg in df_plot["segment"]
                ]
                text_vals = (
                    [f"{v:.2f}%" for v in df_plot[y_col]]
                    if metric_mode == "Revenue (%)"
                    else [f"{v:,}" for v in df_plot[y_col]]
                    if metric_mode == "Pelanggan"
                    else [f"${v:.2f}" for v in df_plot[y_col]]
                )
                fig_hero = go.Figure(
                    go.Bar(
                        x=df_plot["segment"],
                        y=df_plot[y_col],
                        marker=dict(color=colors, line=dict(color="rgba(255,255,255,0.10)", width=1)),
                        marker_cornerradius=12,
                        width=0.44,
                        text=text_vals,
                        textposition="outside",
                        textfont=dict(color="#f8fafc", size=12),
                    )
                )
                style_plotly_glass(fig_hero, height=285, show_legend=False, y_title=y_lbl)
                fig_hero.update_yaxes(range=[0, df_plot[y_col].max() * 1.22])

            st.plotly_chart(fig_hero, width="stretch")

        st.markdown(
            """
            <div class="insight-strip">
                💡 <b>Insight Utama:</b> Segmen <b>Champions (High-Value)</b> hanya berjumlah <b>34.01%</b> dari total pelanggan,
                namun menyumbang <b>62.16%</b> dari total revenue — dengan rata-rata belanja (<b>$98.31</b>) lebih dari <b>3× lipat</b> segmen lain ($30.69 – $31.00).
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)

        # Row 3: Bottom Glass Customer Explorer Table (inspired by Transactions table in image)
        with st.container(border=True):
            t_col1, t_col2, t_col3 = st.columns([0.44, 0.30, 0.26])
            with t_col1:
                search_q = st.text_input(
                    "Cari Customer ID",
                    placeholder="🔍 Cari Customer ID (mis. CUS-0005M)...",
                    label_visibility="collapsed",
                )
            with t_col2:
                seg_filter = st.selectbox(
                    "Filter Segmen",
                    ["Semua Segmen"] + segment_profile["segment"].tolist(),
                    label_visibility="collapsed",
                )
            with t_col3:
                ch_filter = st.selectbox(
                    "Filter Kanal",
                    ["Semua Kanal", "Tablet", "Mobile", "Desktop"],
                    label_visibility="collapsed",
                )

            if user_df is not None:
                df_view = user_df
                if seg_filter != "Semua Segmen" and "segment" in df_view.columns:
                    df_view = df_view[df_view["segment"] == seg_filter]
                if ch_filter != "Semua Kanal" and "main_channel" in df_view.columns:
                    df_view = df_view[df_view["main_channel"] == ch_filter]
                if search_q.strip() and "customer_id" in df_view.columns:
                    df_view = df_view[
                        df_view["customer_id"].astype(str).str.contains(search_q.strip(), case=False, na=False)
                    ]

                top_rows = df_view.head(8)
                rows_html = ""
                for _, r in top_rows.iterrows():
                    cid = html.escape(str(r.get("customer_id", "-")))
                    ch = html.escape(str(r.get("main_channel", "-")))
                    mon = f"${float(r.get('Monetary', 0)):,.2f}"
                    rec = f"{int(float(r.get('Recency', 0)))} hari"
                    seg = str(r.get("segment", "-"))
                    pill_cls = SEGMENT_PILL_CLASS.get(seg, "pill-slate")
                    seg_lbl = html.escape(SEGMENT_SHORT.get(seg, seg))
                    rows_html += (
                        f"<tr>"
                        f"<td>{cid}</td>"
                        f"<td>{ch}</td>"
                        f"<td>{mon}</td>"
                        f"<td>{rec}</td>"
                        f"<td><span class='kpi-pill {pill_cls}'>{seg_lbl}</span></td>"
                        f"</tr>"
                    )

                if not rows_html:
                    rows_html = "<tr><td colspan='5' style='text-align:center;color:#64748b;'>Tidak ada data yang cocok dengan filter.</td></tr>"

                st.markdown(
                    f"""
                    <div style="display:flex;justify-content:space-between;align-items:center;margin:6px 0 2px 0;">
                        <span style="font-size:13px;font-weight:600;color:#e2e8f0;">Sampel Data Pelanggan</span>
                        <span style="font-size:11.5px;color:#64748b;">Menampilkan {len(top_rows)} dari {len(df_view):,} baris</span>
                    </div>
                    <div class="glass-table-wrap">
                        <table class="glass-table">
                            <thead>
                                <tr>
                                    <th>Customer ID</th>
                                    <th>Main Channel</th>
                                    <th>Monetary</th>
                                    <th>Recency</th>
                                    <th>Segment</th>
                                </tr>
                            </thead>
                            <tbody>{rows_html}</tbody>
                        </table>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                st.info("File `customer_segments.csv` tidak ditemukan. Unggah CSV di sidebar untuk melihat tabel pelanggan.")

    # Right Summary Rail (inspired by right panel in reference image)
    with right_col:
        # 1. Dark Metallic Glass Hero Card (inspired by Visa Card)
        st.markdown(
            """
            <div class="hero-glass-card">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                    <span class="hero-tag">✦ Top Revenue Segment</span>
                    <span style="font-size:12px;color:#94a3b8;font-weight:600;">K = 3</span>
                </div>
                <div style="margin:14px 0 8px 0;">
                    <span class="hero-chip"></span>
                </div>
                <div class="hero-main-val">62.16%</div>
                <div class="hero-sub">Champions (High-Value) Revenue Share</div>
                <div class="hero-footer">
                    <div>
                        <div style="font-size:10.5px;color:#64748b;">Avg Monetary</div>
                        <div style="font-size:14px;font-weight:700;color:#f8fafc;">$98.31</div>
                    </div>
                    <div>
                        <div style="font-size:10.5px;color:#64748b;">Pelanggan</div>
                        <div style="font-size:14px;font-weight:700;color:#f8fafc;">165,950</div>
                    </div>
                    <div style="text-align:right;">
                        <span class="kpi-pill pill-orange">VIP Tier</span>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # 2. Segmented Share Breakdown (inspired by Smart Spending Limits)
        with st.container(border=True):
            st.markdown(
                """
                <div style="font-size:12.5px;color:#94a3b8;font-weight:500;">Segment Revenue Share</div>
                <div style="font-size:21px;font-weight:700;color:#f8fafc;margin-top:2px;font-variant-numeric:tabular-nums;">
                    $26.25M <span style="font-size:12px;font-weight:400;color:#64748b;">dari 487,951 pelanggan</span>
                </div>
                <div style="font-size:11.5px;color:#64748b;margin-top:10px;">Proporsi Kontribusi Segmen</div>
                <div class="seg-bar-wrap">
                    <div class="seg-bar-part" style="width:62.16%;background:linear-gradient(90deg,#ff7a33,#f95715);"></div>
                    <div class="seg-bar-part" style="width:19.05%;background:#f87171;"></div>
                    <div class="seg-bar-part" style="width:18.79%;background:#38bdf8;"></div>
                </div>
                <div class="seg-legend-grid">
                    <div class="seg-legend-item"><span class="seg-dot" style="background:#ff7a33;"></span>Champions (62.2%)</div>
                    <div class="seg-legend-item"><span class="seg-dot" style="background:#f87171;"></span>At-Risk (19.1%)</div>
                    <div class="seg-legend-item"><span class="seg-dot" style="background:#38bdf8;"></span>Potential (18.8%)</div>
                    <div class="seg-legend-item"><span class="seg-dot" style="background:#64748b;"></span>Silhouette (0.14)</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)

        # 3. Multi-Kanal List Card (inspired by Bill & Payment)
        with st.container(border=True):
            st.markdown(
                '<div style="font-size:14px;font-weight:600;color:#f8fafc;margin-bottom:10px;">Performa Multi-Kanal</div>',
                unsafe_allow_html=True,
            )
            icons = {"Tablet": "📱", "Mobile": "📲", "Desktop": "💻"}
            for _, ch in channel_df.iterrows():
                dev = html.escape(str(ch["device_type"]))
                ic = icons.get(ch["device_type"], "🛒")
                rev_m = ch["revenue"] / 1_000_000
                st.markdown(
                    f"""
                    <div class="channel-row">
                        <div class="channel-left">
                            <div class="channel-icon">{ic}</div>
                            <div>
                                <div class="channel-name">{dev}</div>
                                <div class="channel-meta">{int(ch['orders']):,} orders · AOV ${ch['avg_order_value']:.2f}</div>
                            </div>
                        </div>
                        <div class="channel-right">
                            <div class="channel-rev">${rev_m:.2f}M</div>
                            <span class="kpi-pill pill-slate">{ch['share_pct']:.1f}%</span>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            # Mini Donut for Channel Share inside the same glass card
            fig_ch = px.pie(
                channel_df,
                names="device_type",
                values="revenue",
                hole=0.62,
                color="device_type",
                color_discrete_map={"Tablet": "#ff7a33", "Mobile": "#38bdf8", "Desktop": "#64748b"},
            )
            fig_ch.update_traces(textinfo="percent", textfont=dict(color="#f8fafc", size=11))
            style_plotly_glass(fig_ch, height=195, show_legend=True)
            fig_ch.update_layout(margin=dict(l=4, r=4, t=24, b=4))
            st.plotly_chart(fig_ch, width="stretch")


# ==========================================
# 7. PAGE 2: EVALUASI K-MEANS++
# ==========================================
elif st.session_state.active_page == "eval":
    st.markdown(
        """
        <div class="insight-strip">
            🤖 Evaluasi dilakukan pada sampel <b>20,000 pelanggan</b> menggunakan 4 metrik:
            <b>Elbow (Inertia)</b>, <b>Silhouette Score</b>, <b>Davies-Bouldin Index</b>, dan <b>Calinski-Harabasz Index</b>.
            Pada rentang bisnis yang mudah diinterpretasikan (<code>K = 3–6</code>), <b>K = 3</b> dipilih karena memiliki Silhouette Score tertinggi (<b>0.1449</b>).
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

    with st.container(border=True):
        fig_eval = make_subplots(
            rows=2,
            cols=2,
            subplot_titles=(
                "Elbow Method (Inertia) ↓",
                "Silhouette Score ↑",
                "Davies-Bouldin Index ↓",
                "Calinski-Harabasz Index ↑",
            ),
        )
        metrics_cfg = [
            ("inertia", 1, 1, "#ff7a33"),
            ("silhouette", 1, 2, "#38bdf8"),
            ("davies_bouldin", 2, 1, "#f87171"),
            ("calinski_harabasz", 2, 2, "#4ade80"),
        ]
        for col_name, r, c, clr in metrics_cfg:
            fig_eval.add_trace(
                go.Scatter(
                    x=k_eval["k"],
                    y=k_eval[col_name],
                    mode="lines+markers",
                    line=dict(color=clr, width=2.5),
                    marker=dict(
                        size=[12 if kv == 3 else 7 for kv in k_eval["k"]],
                        color=["#ffffff" if kv == 3 else clr for kv in k_eval["k"]],
                        line=dict(color=clr, width=2),
                    ),
                    name=col_name,
                ),
                row=r,
                col=c,
            )
            fig_eval.add_vline(x=3, line_dash="dash", line_color="rgba(255, 122, 51, 0.45)", row=r, col=c)

        style_plotly_glass(fig_eval, height=500, show_legend=False)
        fig_eval.update_annotations(font=dict(color="#e2e8f0", size=13))
        st.plotly_chart(fig_eval, width="stretch")

        with st.expander("📋 Lihat Tabel Metrik Evaluasi K = 2..10"):
            st.dataframe(k_eval, width="stretch", hide_index=True)

    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

    with st.container(border=True):
        z_matrix = centroid_std.set_index("segment")[FEATURES]
        fig_hm = px.imshow(
            z_matrix,
            text_auto=".2f",
            color_continuous_scale=["#ef4444", "#1e293b", "#ff7a33"],
            color_continuous_midpoint=0,
            aspect="auto",
            title="Heatmap Centroid Klaster (Z-Score)",
        )
        style_plotly_glass(fig_hm, height=340, show_legend=False)
        fig_hm.update_traces(textfont=dict(size=12))
        fig_hm.update_xaxes(tickangle=-20, dtick=1)
        fig_hm.update_layout(margin=dict(l=16, r=24, t=48, b=60))
        st.plotly_chart(fig_hm, width="stretch")

    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

    with st.container(border=True):
        snake_df = centroid_std.melt(
            id_vars=["cluster", "segment"],
            value_vars=FEATURES,
            var_name="Fitur",
            value_name="Z-Score",
        )
        fig_snake = px.line(
            snake_df,
            x="Fitur",
            y="Z-Score",
            color="segment",
            markers=True,
            color_discrete_map=SEGMENT_COLORS,
            title="Snake Plot — Karakteristik Pembeda Klaster",
        )
        fig_snake.add_hline(y=0, line_dash="dash", line_color="rgba(255,255,255,0.25)")
        style_plotly_glass(fig_snake, height=380, show_legend=True)
        fig_snake.update_xaxes(title_text=None, tickangle=-20, dtick=1)
        fig_snake.update_layout(
            legend=dict(
                orientation="h",
                yanchor="top",
                y=-0.26,
                xanchor="center",
                x=0.5,
                title=None,
            ),
            margin=dict(l=16, r=16, t=48, b=90),
        )
        st.plotly_chart(fig_snake, width="stretch")


# ==========================================
# 8. PAGE 3: PROFIL 3 SEGMEN (7 FITUR)
# ==========================================
elif st.session_state.active_page == "profile":
    with st.container(border=True):
        selected_segments = st.multiselect(
            "Filter Segmen:",
            options=segment_profile["segment"].tolist(),
            default=segment_profile["segment"].tolist(),
        )
        filtered_prof = segment_profile[segment_profile["segment"].isin(selected_segments)]

        st.dataframe(
            filtered_prof.style.format(
                {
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
                }
            ),
            width="stretch",
            hide_index=True,
        )

    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

    c_left, c_right = st.columns([1.2, 1.0], gap="medium")
    with c_left:
        with st.container(border=True):
            feat_choice = st.selectbox("Pilih Fitur untuk Perbandingan Visual:", FEATURES, index=2)
            fig_feat = go.Figure(
                go.Bar(
                    x=filtered_prof["segment"],
                    y=filtered_prof[feat_choice],
                    marker=dict(
                        color=[SEGMENT_COLORS.get(s, "#64748b") for s in filtered_prof["segment"]],
                        line=dict(color="rgba(255,255,255,0.12)", width=1),
                    ),
                    marker_cornerradius=12,
                    width=0.45,
                    text=[f"{v:.2f}" for v in filtered_prof[feat_choice]],
                    textposition="outside",
                    textfont=dict(color="#f8fafc", size=12),
                )
            )
            style_plotly_glass(
                fig_feat,
                height=340,
                show_legend=False,
                y_title=feat_choice,
            )
            fig_feat.update_layout(title=f"Rata-rata {feat_choice} per Segmen")
            if len(filtered_prof) > 0:
                fig_feat.update_yaxes(range=[0, max(filtered_prof[feat_choice].max() * 1.22, 1)])
            st.plotly_chart(fig_feat, width="stretch")

    with c_right:
        with st.container(border=True):
            st.markdown(
                '<div style="font-size:14px;font-weight:600;color:#f8fafc;margin-bottom:6px;">Preview Data Pelanggan (50 Baris Pertama)</div>',
                unsafe_allow_html=True,
            )
            if user_df is not None:
                st.dataframe(user_df.head(50), height=350, width="stretch", hide_index=True)
            else:
                st.info("Belum ada data CSV dimuat.")


# ==========================================
# 9. PAGE 4: STRATEGI BISNIS & SIMULASI
# ==========================================
elif st.session_state.active_page == "strategy":
    col_a, col_b, col_c = st.columns(3, gap="medium")
    with col_a:
        st.markdown(
            """
            <div class="strategy-card orange">
                <div class="strategy-title">🏆 Champions (High-Value)</div>
                <div class="strategy-text">
                    <b>Karakteristik:</b> Monetary tertinggi (<code>$98.31</code>), menyumbang <b>62.16% revenue</b>,
                    sensitif diskon (<code>0.19</code>), margin lebih rendah (<code>0.29</code>).
                    <ul>
                        <li>Program <b>VIP / Loyalty Tier</b> dengan akses eksklusif produk baru.</li>
                        <li><b>Bundling &amp; Cross-selling</b> produk margin tinggi untuk menaikkan profitabilitas tanpa harus selalu diskon besar.</li>
                        <li>Prioritas layanan pelanggan &amp; pengiriman ekspres.</li>
                    </ul>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_b:
        st.markdown(
            """
            <div class="strategy-card blue">
                <div class="strategy-title">🌱 Potential / Need Attention</div>
                <div class="strategy-text">
                    <b>Karakteristik:</b> Monetary sedang (<code>$30.69</code>), margin tinggi (<code>0.41</code>),
                    latensi pengiriman lebih cepat (Z-score <code>-0.90</code>).
                    <ul>
                        <li><b>Targeted Promo / Voucher</b> berbasis kategori untuk menaikkan <i>Frequency</i> dan <i>Monetary</i>.</li>
                        <li>Kampanye <b>re-engagement</b> via email/push notification dengan rekomendasi produk personal.</li>
                        <li>Manfaatkan margin tinggi (<code>0.41</code>) sebagai ruang untuk promo terukur.</li>
                    </ul>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_c:
        st.markdown(
            """
            <div class="strategy-card red">
                <div class="strategy-title">⚠️ At-Risk / Hibernating</div>
                <div class="strategy-text">
                    <b>Karakteristik:</b> Monetary rendah (<code>$31.00</code>), Recency paling lama (<code>367.42</code> hari),
                    latensi pengiriman tinggi (Z-score <code>+0.90</code>).
                    <ul>
                        <li><b>Win-back Campaign</b> dengan insentif <i>free shipping</i> atau diskon terbatas waktu.</li>
                        <li><b>Evaluasi Logistik:</b> perbaiki SLA pengiriman karena keterlambatan berpotensi memicu churn.</li>
                        <li>Survei kepuasan singkat untuk mengidentifikasi kendala belanja.</li>
                    </ul>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height: 14px;'></div>", unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown(
            """
            <div style="font-size:17px;font-weight:700;color:#f8fafc;">🧮 Simulasi Prediksi Segmen Pelanggan</div>
            <div style="font-size:12.5px;color:#64748b;margin-bottom:14px;">
                Masukkan metrik pelanggan untuk mengestimasi segmen terdekat berdasarkan profil centroid Colab.
            </div>
            """,
            unsafe_allow_html=True,
        )

        s1, s2, s3, s4 = st.columns(4)
        in_monetary = s1.number_input("Monetary ($)", min_value=0.0, max_value=1000.0, value=95.0, step=5.0)
        in_discount = s2.slider("Discount Applied (0–0.5)", 0.0, 0.5, 0.18, 0.01)
        in_margin = s3.slider("Profit Margin (0–1)", 0.0, 1.0, 0.30, 0.01)
        in_latency = s4.number_input("Delivery Latency (hari)", min_value=1.0, max_value=30.0, value=7.5, step=0.5)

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
        pred_pill = SEGMENT_PILL_CLASS.get(pred_seg, "pill-orange")

        st.markdown(
            f"""
            <div class="insight-strip" style="display:flex;justify-content:space-between;align-items:center;margin-top:12px;">
                <div>
                    <span style="color:#94a3b8;">Hasil Prediksi Segmen Terdekat:</span>
                    <b style="color:#ffffff;font-size:15px;margin-left:6px;">{html.escape(pred_seg)}</b>
                </div>
                <span class="kpi-pill {pred_pill}">Jarak Centroid: {dists[pred_seg]:.2f}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
