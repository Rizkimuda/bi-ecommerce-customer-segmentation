import os
import html
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ==========================================
# 1. PAGE CONFIG & DUAL THEME (DARK DEFAULT + LIGHT)
# ==========================================
st.set_page_config(
    page_title="BI Dashboard — Segmentasi Pelanggan E-Commerce",
    page_icon=":material/analytics:",
    layout="wide",
    initial_sidebar_state="expanded",
)

if "theme_mode" not in st.session_state:
    st.session_state.theme_mode = "dark"

is_dark = st.session_state.theme_mode == "dark"

T = (
    {
        "text_primary": "#F8FAFC",
        "text_secondary": "#94A3B8",
        "text_muted": "#64748B",
        "accent": "#FF6B00",
        "accent_soft_text": "#FB923C",
        "bar_muted": "#2A2E3B",
        "bar_line": "rgba(255,255,255,0.08)",
        "plotly_template": "plotly_dark",
        "grid_color": "rgba(255,255,255,0.06)",
        "line_color": "rgba(255,255,255,0.08)",
        "hover_bg": "rgba(16, 18, 26, 0.94)",
        "hover_border": "rgba(255, 107, 0, 0.45)",
        "hm_mid": "#1E293B",
        "hline": "rgba(255,255,255,0.25)",
        "k3_fill": "#FFFFFF",
    }
    if is_dark
    else {
        "text_primary": "#0F172A",
        "text_secondary": "#475569",
        "text_muted": "#64748B",
        "accent": "#EA580C",
        "accent_soft_text": "#C2410C",
        "bar_muted": "#CBD5E1",
        "bar_line": "#E2E8F0",
        "plotly_template": "plotly_white",
        "grid_color": "#F1F5F9",
        "line_color": "#E2E8F0",
        "hover_bg": "#FFFFFF",
        "hover_border": "#FED7AA",
        "hm_mid": "#F8FAFC",
        "hline": "#94A3B8",
        "k3_fill": "#FFFFFF",
    }
)

THEME_VARS = (
    """
    --bg-app: #090a0f;
    --bg-app-image:
        radial-gradient(circle at 72% 18%, rgba(255, 107, 0, 0.11) 0%, rgba(255, 107, 0, 0.0) 42%),
        radial-gradient(circle at 18% 82%, rgba(56, 189, 248, 0.06) 0%, rgba(56, 189, 248, 0.0) 40%),
        radial-gradient(circle at 50% 50%, #0d0f17 0%, #08090d 100%);
    --bg-header: rgba(9, 10, 15, 0.72);
    --bg-sidebar: linear-gradient(180deg, rgba(16, 18, 25, 0.94) 0%, rgba(11, 13, 18, 0.97) 100%);
    --bg-card: linear-gradient(145deg, rgba(24, 26, 36, 0.78), rgba(14, 16, 22, 0.68));
    --bg-hero:
        radial-gradient(circle at 85% 18%, rgba(255, 107, 0, 0.22), transparent 52%),
        linear-gradient(135deg, rgba(42, 46, 58, 0.85) 0%, rgba(19, 21, 28, 0.92) 58%, rgba(13, 14, 19, 0.95) 100%);
    --bg-surface: rgba(255, 255, 255, 0.03);
    --bg-surface-hover: rgba(255, 255, 255, 0.06);
    --bg-input: rgba(255, 255, 255, 0.04);
    --border-subtle: rgba(255, 255, 255, 0.08);
    --border-strong: rgba(255, 255, 255, 0.14);
    --text-primary: #F8FAFC;
    --text-secondary: #94A3B8;
    --text-muted: #64748B;
    --accent-orange: #FF6B00;
    --accent-orange-deep: #EA580C;
    --accent-orange-light: #FB923C;
    --accent-soft: rgba(255, 107, 0, 0.13);
    --accent-border: rgba(255, 107, 0, 0.34);
    --shadow-card: 0 10px 30px rgba(0, 0, 0, 0.35);
    --dialog-bg: #111319;
    --dialog-border: rgba(255, 255, 255, 0.12);
    --dialog-card-bg: rgba(255, 255, 255, 0.035);
    --scroll-thumb: rgba(255, 255, 255, 0.16);
    --pill-orange-bg: rgba(249, 115, 22, 0.14);
    --pill-orange-fg: #FB923C;
    --pill-orange-bd: rgba(249, 115, 22, 0.28);
    --pill-green-bg: rgba(34, 197, 94, 0.14);
    --pill-green-fg: #4ADE80;
    --pill-green-bd: rgba(34, 197, 94, 0.26);
    --pill-blue-bg: rgba(56, 189, 248, 0.14);
    --pill-blue-fg: #38BDF8;
    --pill-blue-bd: rgba(56, 189, 248, 0.26);
    --pill-red-bg: rgba(239, 68, 68, 0.14);
    --pill-red-fg: #F87171;
    --pill-red-bd: rgba(239, 68, 68, 0.26);
    --pill-slate-bg: rgba(255, 255, 255, 0.06);
    --pill-slate-fg: #CBD5E1;
    --pill-slate-bd: rgba(255, 255, 255, 0.12);
    """
    if is_dark
    else """
    --bg-app: #FFFFFF;
    --bg-app-image: none;
    --bg-header: rgba(255, 255, 255, 0.88);
    --bg-sidebar: #F8FAFC;
    --bg-card: #FFFFFF;
    --bg-hero: linear-gradient(135deg, #FFF7ED 0%, #FFFFFF 68%);
    --bg-surface: #F8FAFC;
    --bg-surface-hover: #F1F5F9;
    --bg-input: #FFFFFF;
    --border-subtle: #E2E8F0;
    --border-strong: #CBD5E1;
    --text-primary: #0F172A;
    --text-secondary: #475569;
    --text-muted: #64748B;
    --accent-orange: #EA580C;
    --accent-orange-deep: #C2410C;
    --accent-orange-light: #EA580C;
    --accent-soft: #FFF7ED;
    --accent-border: #FED7AA;
    --shadow-card: 0 1px 3px rgba(15, 23, 42, 0.06), 0 4px 12px rgba(15, 23, 42, 0.03);
    --dialog-bg: #FFFFFF;
    --dialog-border: #E2E8F0;
    --dialog-card-bg: #F8FAFC;
    --scroll-thumb: #CBD5E1;
    --pill-orange-bg: #FFF7ED;
    --pill-orange-fg: #C2410C;
    --pill-orange-bd: #FED7AA;
    --pill-green-bg: #ECFDF5;
    --pill-green-fg: #047857;
    --pill-green-bd: #A7F3D0;
    --pill-blue-bg: #EFF6FF;
    --pill-blue-fg: #1D4ED8;
    --pill-blue-bd: #BFDBFE;
    --pill-red-bg: #FEF2F2;
    --pill-red-fg: #B91C1C;
    --pill-red-bd: #FECACA;
    --pill-slate-bg: #F1F5F9;
    --pill-slate-fg: #334155;
    --pill-slate-bd: #CBD5E1;
    """
)

APP_CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {{
    {THEME_VARS}
}}

html, body, [class*="css"] {{
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}}

/* Main App Canvas */
.stApp {{
    background-color: var(--bg-app) !important;
    background-image: var(--bg-app-image) !important;
    color: var(--text-primary) !important;
}}

header[data-testid="stHeader"] {{
    background: var(--bg-header) !important;
    backdrop-filter: blur(10px) !important;
}}

.block-container {{
    padding-top: 1.4rem !important;
    padding-bottom: 2.2rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
    max-width: 1480px;
}}

/* Sidebar */
section[data-testid="stSidebar"] {{
    background: var(--bg-sidebar) !important;
    border-right: 1px solid var(--border-subtle) !important;
}}

section[data-testid="stSidebar"] .block-container {{
    padding-top: 1.2rem !important;
    padding-left: 1rem !important;
    padding-right: 1rem !important;
}}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {{
    color: var(--text-secondary);
}}

/* Card Container Wrapper (for st.container(border=True)) */
[data-testid="stVerticalBlockBorderWrapper"] {{
    background: var(--bg-card) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: 15px !important;
    box-shadow: var(--shadow-card) !important;
    padding: 18px 20px !important;
}}

/* Sidebar Brand Header */
.sidebar-brand {{
    display: flex;
    align-items: center;
    gap: 11px;
    padding: 6px 4px 14px 4px;
    margin-bottom: 8px;
    border-bottom: 1px solid var(--border-subtle);
}}
.sidebar-logo {{
    width: 36px;
    height: 36px;
    border-radius: 10px;
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
    color: var(--accent-orange);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}}
.sidebar-brand-title {{
    font-size: 15px;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1.2;
}}
.sidebar-brand-sub {{
    font-size: 11px;
    color: var(--text-muted);
    letter-spacing: 0.02em;
}}
.sidebar-section-label {{
    font-size: 10.5px;
    font-weight: 700;
    letter-spacing: 0.10em;
    color: var(--text-muted);
    text-transform: uppercase;
    margin: 14px 0 6px 6px;
}}

/* Sidebar Nav Buttons */
section[data-testid="stSidebar"] div.stButton > button {{
    width: 100%;
    justify-content: flex-start !important;
    text-align: left !important;
    padding: 0.56rem 0.85rem !important;
    border-radius: 10px !important;
    font-size: 13.5px !important;
    font-weight: 500 !important;
    transition: all 0.16s ease !important;
    margin-bottom: 2px !important;
}}
section[data-testid="stSidebar"] div.stButton > button[kind="secondary"] {{
    background: transparent !important;
    border: 1px solid transparent !important;
    color: var(--text-secondary) !important;
    box-shadow: none !important;
}}
section[data-testid="stSidebar"] div.stButton > button[kind="secondary"]:hover {{
    background: var(--bg-surface-hover) !important;
    border: 1px solid var(--border-subtle) !important;
    color: var(--text-primary) !important;
}}
section[data-testid="stSidebar"] div.stButton > button[kind="primary"] {{
    background: var(--accent-soft) !important;
    border: 1px solid var(--accent-border) !important;
    border-left: 3px solid var(--accent-orange) !important;
    color: var(--text-primary) !important;
    font-weight: 600 !important;
}}

/* Global Buttons (Main Canvas & Dialog) */
.stMain div.stButton > button[kind="primary"],
.stMain div.stDownloadButton > button[kind="primary"],
div[role="dialog"] div.stButton > button[kind="primary"] {{
    background: linear-gradient(135deg, #FF6B00 0%, #EA580C 100%) !important;
    border: 1px solid rgba(255, 140, 60, 0.45) !important;
    color: #FFFFFF !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 13px !important;
    padding: 0.48rem 1rem !important;
    box-shadow: 0 4px 16px rgba(255, 107, 0, 0.28) !important;
    transition: all 0.16s ease !important;
}}
.stMain div.stButton > button[kind="primary"]:hover,
div[role="dialog"] div.stButton > button[kind="primary"]:hover {{
    transform: translateY(-1px);
    box-shadow: 0 6px 20px rgba(255, 107, 0, 0.40) !important;
}}
.stMain div.stButton > button[kind="secondary"],
.stMain div.stDownloadButton > button,
div[role="dialog"] div.stButton > button[kind="secondary"] {{
    background: var(--bg-surface) !important;
    border: 1px solid var(--border-strong) !important;
    color: var(--text-primary) !important;
    border-radius: 10px !important;
    font-weight: 500 !important;
    font-size: 13px !important;
    padding: 0.48rem 0.95rem !important;
    transition: all 0.16s ease !important;
}}
.stMain div.stButton > button[kind="secondary"]:hover,
.stMain div.stDownloadButton > button:hover,
div[role="dialog"] div.stButton > button[kind="secondary"]:hover {{
    background: var(--bg-surface-hover) !important;
    border-color: var(--accent-border) !important;
}}

/* Custom KPI Cards */
.kpi-card {{
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-radius: 14px;
    padding: 14px 16px;
    box-shadow: var(--shadow-card);
    transition: transform 0.18s ease, border-color 0.18s ease;
    overflow: hidden;
    min-width: 0;
    box-sizing: border-box;
    height: 100%;
}}
.kpi-card:hover {{
    transform: translateY(-2px);
    border-color: var(--accent-border);
}}
.kpi-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(155px, 1fr));
    gap: 12px;
    width: 100%;
}}
.kpi-label {{
    font-size: clamp(11px, 0.9vw, 12px);
    font-weight: 500;
    color: var(--text-secondary);
    margin-bottom: 10px;
    letter-spacing: 0.01em;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}}
.kpi-bottom {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 6px 8px;
}}
.kpi-value {{
    font-size: clamp(18px, 1.5vw, 24px);
    font-weight: 700;
    color: var(--text-primary);
    font-variant-numeric: tabular-nums;
    letter-spacing: -0.02em;
    line-height: 1.1;
}}
.kpi-pill {{
    font-size: 11px;
    font-weight: 600;
    padding: 4px 9px;
    border-radius: 999px;
    white-space: nowrap;
}}
.pill-orange {{
    background: var(--pill-orange-bg);
    color: var(--pill-orange-fg);
    border: 1px solid var(--pill-orange-bd);
}}
.pill-green {{
    background: var(--pill-green-bg);
    color: var(--pill-green-fg);
    border: 1px solid var(--pill-green-bd);
}}
.pill-blue {{
    background: var(--pill-blue-bg);
    color: var(--pill-blue-fg);
    border: 1px solid var(--pill-blue-bd);
}}
.pill-red {{
    background: var(--pill-red-bg);
    color: var(--pill-red-fg);
    border: 1px solid var(--pill-red-bd);
}}
.pill-slate {{
    background: var(--pill-slate-bg);
    color: var(--pill-slate-fg);
    border: 1px solid var(--pill-slate-bd);
}}

/* Hero Highlight Card */
.hero-card {{
    background: var(--bg-hero);
    border: 1px solid var(--border-strong);
    border-top: 3px solid var(--accent-orange);
    border-radius: 16px;
    padding: 20px 22px;
    box-shadow: var(--shadow-card);
    position: relative;
    overflow: hidden;
    margin-bottom: 14px;
}}
.hero-chip {{
    display: inline-block;
    width: 32px;
    height: 22px;
    border-radius: 5px;
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
}}
.hero-tag {{
    font-size: 10.5px;
    font-weight: 700;
    letter-spacing: 0.10em;
    text-transform: uppercase;
    color: var(--accent-orange-light);
}}
.hero-main-val {{
    font-size: 28px;
    font-weight: 800;
    color: var(--text-primary);
    font-variant-numeric: tabular-nums;
    letter-spacing: -0.02em;
    margin: 6px 0 2px 0;
}}
.hero-sub {{
    font-size: 12.5px;
    color: var(--text-secondary);
}}
.hero-footer {{
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    margin-top: 18px;
    padding-top: 12px;
    border-top: 1px solid var(--border-subtle);
}}

/* Segmented Bar */
.seg-bar-wrap {{
    display: flex;
    gap: 5px;
    height: 11px;
    width: 100%;
    margin: 12px 0 14px 0;
}}
.seg-bar-part {{
    height: 100%;
    border-radius: 4px;
}}
.seg-legend-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px 12px;
    font-size: 12px;
    color: var(--text-secondary);
}}
.seg-legend-item {{
    display: flex;
    align-items: center;
    gap: 7px;
}}
.seg-dot {{
    width: 9px;
    height: 9px;
    border-radius: 3px;
    flex-shrink: 0;
}}

/* Channel List Rows */
.channel-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 11px 12px;
    border-radius: 12px;
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    margin-bottom: 8px;
}}
.channel-row:last-child {{
    margin-bottom: 0;
}}
.channel-left {{
    display: flex;
    align-items: center;
    gap: 11px;
}}
.channel-icon {{
    width: 36px;
    height: 36px;
    border-radius: 10px;
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
    color: var(--accent-orange);
    display: flex;
    align-items: center;
    justify-content: center;
}}
.channel-name {{
    font-size: 13.5px;
    font-weight: 600;
    color: var(--text-primary);
}}
.channel-meta {{
    font-size: 11.5px;
    color: var(--text-muted);
}}
.channel-right {{
    text-align: right;
}}
.channel-rev {{
    font-size: 13.5px;
    font-weight: 700;
    color: var(--text-primary);
    font-variant-numeric: tabular-nums;
}}

/* Custom Data Table */
.theme-table-wrap {{
    width: 100%;
    overflow-x: auto;
    margin-top: 8px;
}}
.theme-table {{
    width: 100%;
    border-collapse: separate;
    border-spacing: 0 6px;
    font-size: 13px;
}}
.theme-table th {{
    text-align: left;
    font-size: 11.5px;
    font-weight: 600;
    color: var(--text-muted);
    padding: 6px 12px 8px 12px;
    border-bottom: 1px solid var(--border-subtle);
    text-transform: uppercase;
    letter-spacing: 0.04em;
}}
.theme-table td {{
    padding: 11px 12px;
    background: var(--bg-surface);
    color: var(--text-secondary);
    border-top: 1px solid var(--border-subtle);
    border-bottom: 1px solid var(--border-subtle);
    font-variant-numeric: tabular-nums;
}}
.theme-table td:first-child {{
    border-left: 1px solid var(--border-subtle);
    border-radius: 10px 0 0 10px;
    font-weight: 600;
    color: var(--text-primary);
}}
.theme-table td:last-child {{
    border-right: 1px solid var(--border-subtle);
    border-radius: 0 10px 10px 0;
}}
.theme-table tr:hover td {{
    background: var(--bg-surface-hover);
}}

/* Sidebar Bottom Highlight Card */
.sidebar-status-card {{
    background: var(--bg-hero);
    border: 1px solid var(--accent-border);
    border-radius: 14px;
    padding: 14px 14px;
    margin-top: 14px;
    box-shadow: var(--shadow-card);
}}
.sidebar-status-title {{
    font-size: 13.5px;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 4px;
    display: flex;
    align-items: center;
    gap: 6px;
}}
.sidebar-status-desc {{
    font-size: 11.5px;
    color: var(--text-secondary);
    line-height: 1.45;
    margin-bottom: 10px;
}}
.sidebar-status-badge {{
    display: inline-block;
    background: linear-gradient(135deg, #FF6B00 0%, #EA580C 100%);
    color: #FFFFFF;
    font-size: 11px;
    font-weight: 600;
    padding: 5px 11px;
    border-radius: 8px;
}}

/* Strategy Cards */
.strategy-card {{
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-radius: 14px;
    padding: 20px;
    height: 100%;
    box-shadow: var(--shadow-card);
}}
.strategy-card.orange {{ border-top: 3px solid #FF6B00; }}
.strategy-card.blue   {{ border-top: 3px solid #38BDF8; }}
.strategy-card.red    {{ border-top: 3px solid #EF4444; }}
.strategy-title {{
    font-size: 16px;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 10px;
    display: flex;
    align-items: center;
    gap: 8px;
}}
.strategy-text {{
    font-size: 13px;
    color: var(--text-secondary);
    line-height: 1.6;
}}
.strategy-text ul {{
    padding-left: 18px;
    margin: 8px 0 0 0;
}}
.strategy-text li {{
    margin-bottom: 6px;
}}

/* Insight Strip */
.insight-strip {{
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
    border-left: 3px solid var(--accent-orange);
    border-radius: 12px;
    padding: 13px 16px;
    font-size: 13.5px;
    color: var(--text-primary);
    line-height: 1.5;
    margin: 8px 0 4px 0;
    display: flex;
    align-items: flex-start;
    gap: 10px;
}}
.insight-icon {{
    color: var(--accent-orange);
    flex-shrink: 0;
    margin-top: 2px;
}}

/* ==========================================
   IMMERSIVE CENTERED ONBOARDING MODAL
   ========================================== */
div[data-testid="stDialog"] {{
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
}}
div[role="dialog"] {{
    width: 94vw !important;
    max-width: 1360px !important;
    min-height: 84vh !important;
    margin: auto !important;
    background: var(--dialog-bg) !important;
    border: 1px solid var(--dialog-border) !important;
    border-radius: 22px !important;
    box-shadow: 0 28px 72px rgba(0, 0, 0, 0.50) !important;
    padding: 18px 24px !important;
    color: var(--text-primary) !important;
}}
.onboard-progress-row {{
    display: flex;
    align-items: center;
    gap: 10px;
}}
.onboard-step-badge {{
    font-size: 11.5px;
    font-weight: 700;
    color: var(--accent-orange-light);
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
    padding: 4px 12px;
    border-radius: 999px;
    letter-spacing: 0.04em;
    text-transform: uppercase;
}}
.onboard-eyebrow {{
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--accent-orange);
    margin: 14px 0 8px 0;
}}
.onboard-title {{
    font-size: clamp(24px, 2.4vw, 34px);
    font-weight: 800;
    color: var(--text-primary);
    letter-spacing: -0.025em;
    line-height: 1.2;
    margin: 0 0 12px 0;
}}
.onboard-lead {{
    font-size: 15px;
    font-weight: 400;
    color: var(--text-secondary);
    line-height: 1.65;
    margin: 0 0 26px 0;
    max-width: 960px;
}}
.onboard-grid {{
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 20px;
    margin-bottom: 28px;
}}
@media (max-width: 840px) {{
    .onboard-grid {{
        grid-template-columns: 1fr;
    }}
}}
.onboard-feature-card {{
    background: var(--dialog-card-bg);
    border: 1px solid var(--border-subtle);
    border-radius: 16px;
    padding: 22px 22px;
    display: flex;
    flex-direction: column;
    gap: 12px;
}}
.onboard-feature-icon {{
    width: 38px;
    height: 38px;
    border-radius: 10px;
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
    color: var(--accent-orange);
    display: flex;
    align-items: center;
    justify-content: center;
}}
.onboard-feature-title {{
    font-size: 15px;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1.3;
}}
.onboard-feature-desc {{
    font-size: 13px;
    font-weight: 400;
    color: var(--text-secondary);
    line-height: 1.55;
}}
.onboard-divider {{
    border-top: 1px solid var(--border-subtle);
    margin: 8px 0 16px 0;
}}

/* Inputs, Selectboxes, Radio pills */
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
div[data-testid="stNumberInput"] > div > div {{
    background-color: var(--bg-input) !important;
    border: 1px solid var(--border-strong) !important;
    border-radius: 10px !important;
    color: var(--text-primary) !important;
}}

div[data-testid="stSegmentedControl"] {{
    background: var(--bg-surface);
    border-radius: 10px;
    padding: 3px;
}}

/* File uploader */
section[data-testid="stFileUploaderDropzone"] {{
    background: var(--bg-surface) !important;
    border: 1px dashed var(--border-strong) !important;
    border-radius: 12px !important;
}}

/* Clean Scrollbar */
::-webkit-scrollbar {{ width: 6px; height: 6px; }}
::-webkit-scrollbar-track {{ background: transparent; }}
::-webkit-scrollbar-thumb {{ background: var(--scroll-thumb); border-radius: 999px; }}
::-webkit-scrollbar-thumb:hover {{ background: var(--accent-orange); }}
</style>
"""
st.markdown(APP_CSS, unsafe_allow_html=True)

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
    "Champions (High-Value)": "#FF6B00" if is_dark else "#EA580C",
    "Potential / Need Attention": "#38BDF8" if is_dark else "#0284C7",
    "At-Risk / Hibernating": "#F87171" if is_dark else "#DC2626",
}

SEGMENT_PILL_CLASS = {
    "Champions (High-Value)": "pill-orange",
    "Potential / Need Attention": "pill-blue",
    "At-Risk / Hibernating": "pill-red",
}

SEGMENT_SHORT = {
    "Champions (High-Value)": "Champions",
    "Potential / Need Attention": "Potential",
    "At-Risk / Hibernating": "At-Risk",
}

# Clean minimal inline SVG icons (zero emoji)
SVG_ICONS = {
    "brand": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/></svg>',
    "sparkles": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2l2.4 7.4L22 12l-7.6 2.6L12 22l-2.4-7.4L2 12l7.6-2.6z"/></svg>',
    "info": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>',
    "tablet": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="16" height="20" x="4" y="2" rx="2" ry="2"/><line x1="12" x2="12.01" y1="18" y2="18"/></svg>',
    "mobile": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="14" height="20" x="5" y="2" rx="2" ry="2"/><path d="M12 18h.01"/></svg>',
    "desktop": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="14" x="2" y="3" rx="2"/><line x1="8" x2="16" y1="21" y2="21"/><line x1="12" x2="12" y1="17" y2="21"/></svg>',
    "cart": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="21" r="1"/><circle cx="19" cy="21" r="1"/><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"/></svg>',
    "award": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#FF6B00" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/></svg>',
    "trending": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#38BDF8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/></svg>',
    "alert": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#EF4444" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/><path d="M12 9v4"/><path d="M12 17h.01"/></svg>',
    "sliders": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="4" x2="4" y1="21" y2="14"/><line x1="4" x2="4" y1="10" y2="3"/><line x1="12" x2="12" y1="21" y2="12"/><line x1="12" x2="12" y1="8" y2="3"/><line x1="20" x2="20" y1="21" y2="16"/><line x1="20" x2="20" y1="12" y2="3"/><line x1="2" x2="6" y1="14" y2="14"/><line x1="10" x2="14" y1="8" y2="8"/><line x1="18" x2="22" y1="16" y2="16"/></svg>',
    "users": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
    "layers": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>',
    "filter": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"/></svg>',
    "sun_moon": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/></svg>',
    "target": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>',
}

# ==========================================
# 3. PLOTLY & UI HELPER FUNCTIONS
# ==========================================
def style_plotly_theme(fig, height=340, show_legend=True, x_title="", y_title=""):
    fig.update_layout(
        template=T["plotly_template"],
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Plus Jakarta Sans, sans-serif", color=T["text_secondary"], size=12),
        title_font=dict(size=14, color=T["text_primary"]),
        margin=dict(l=12, r=12, t=36, b=16),
        showlegend=show_legend,
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color=T["text_secondary"], size=11.5),
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
        ),
        hoverlabel=dict(
            bgcolor=T["hover_bg"],
            bordercolor=T["hover_border"],
            font=dict(color=T["text_primary"], size=12),
        ),
    )
    if x_title:
        fig.update_xaxes(title_text=x_title)
    if y_title:
        fig.update_yaxes(title_text=y_title)

    fig.update_xaxes(
        showgrid=False,
        linecolor=T["line_color"],
        tickfont=dict(color=T["text_secondary"]),
        title_font=dict(color=T["text_secondary"], size=12),
    )
    fig.update_yaxes(
        gridcolor=T["grid_color"],
        zerolinecolor=T["line_color"],
        tickfont=dict(color=T["text_secondary"]),
        title_font=dict(color=T["text_secondary"], size=12),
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
# 3B. IMMERSIVE ONBOARDING WALKTHROUGH MODAL
# ==========================================
ONBOARDING_STEPS = [
    {
        "badge": "Langkah 1 dari 4",
        "eyebrow": "GAMBARAN UMUM",
        "title": "Selamat Datang di BI Segmentasi Pelanggan E-Commerce",
        "lead": (
            "Dashboard analitik ini merangkum hasil pemodelan <b>K-Means++</b> pada "
            "<b>487.951 pelanggan unik</b> dari <b>1.000.123 transaksi</b> (2024–2026) "
            "untuk membantu tim bisnis memahami nilai pelanggan secara presisi."
        ),
        "cards": [
            {
                "icon": "users",
                "title": "3 Segmen Pelanggan Utama",
                "desc": "Pelanggan dikelompokkan ke dalam segmen Champions (High-Value), Potential / Need Attention, dan At-Risk / Hibernating.",
            },
            {
                "icon": "layers",
                "title": "7 Fitur Perilaku Terukur",
                "desc": "Analisis mencakup Recency, Frequency, Monetary, Discount Applied, Profit Margin, Delivery Latency, dan Customer Rating.",
            },
            {
                "icon": "target",
                "title": "Keputusan Retensi Presisi",
                "desc": "Membantu alokasi anggaran promosi, program loyalitas VIP, dan perbaikan SLA logistik berbasis data.",
            },
        ],
    },
    {
        "badge": "Langkah 2 dari 4",
        "eyebrow": "METRIK & SEGMEN",
        "title": "Cara Membaca KPI Utama & Karakteristik Segmen",
        "lead": (
            "Bagian atas halaman <b>Overview &amp; Multi-Kanal</b> menyajikan ringkasan performa bisnis "
            "beserta perbandingan kontribusi setiap segmen dan kanal transaksi."
        ),
        "cards": [
            {
                "icon": "brand",
                "title": "4 Kartu KPI Bisnis",
                "desc": "Pantau Total Revenue Bersih ($26.25M), Pelanggan Unik (487,951), Transaksi Bersih (489,897), dan Transaksi Awal (1,000,123).",
            },
            {
                "icon": "award",
                "title": "Dominasi Segmen Champions",
                "desc": "Meski hanya 34.01% dari total pelanggan, segmen Champions menyumbang 62.16% revenue dengan rata-rata belanja $98.31.",
            },
            {
                "icon": "tablet",
                "title": "Performa Multi-Kanal",
                "desc": "Panel kanan menampilkan rincian revenue, jumlah order, dan Average Order Value (AOV) pada kanal Tablet, Mobile, dan Desktop.",
            },
        ],
    },
    {
        "badge": "Langkah 3 dari 4",
        "eyebrow": "NAVIGASI, FILTER & TEMA",
        "title": "Menggunakan Sidebar, Filter Data & Toggle Tema",
        "lead": (
            "Sesuaikan tampilan dashboard dan telusuri baris data pelanggan secara langsung "
            "melalui kontrol navigasi di sidebar dan header."
        ),
        "cards": [
            {
                "icon": "filter",
                "title": "Filter Tabel & Pencarian ID",
                "desc": "Di bagian bawah Overview, cari Customer ID tertentu, saring menurut segmen, atau filter berdasarkan kanal pembelian.",
            },
            {
                "icon": "sliders",
                "title": "Dataset Otomatis & Upload CSV",
                "desc": "Dashboard otomatis memuat customer_segments.csv. Anda juga dapat mengunggah file CSV lain melalui uploader di sidebar.",
            },
            {
                "icon": "sun_moon",
                "title": "Toggle Dark & Light Mode",
                "desc": "Gunakan tombol tema di header kanan atas untuk beralih antara Dark Mode (Hitam-Oren) dan Light Mode (Putih-Oren) kapan saja.",
            },
        ],
    },
    {
        "badge": "Langkah 4 dari 4",
        "eyebrow": "ANALITIK & SIMULASI",
        "title": "Eksplorasi Grafik Interaktif & Prediksi Segmen",
        "lead": (
            "Jelajahi tiga halaman analitik lanjutan di sidebar untuk memvalidasi klaster, "
            "membandingkan profil fitur, dan menyimulasikan segmen pelanggan baru."
        ),
        "cards": [
            {
                "icon": "brand",
                "title": "Evaluasi K-Means++",
                "desc": "Tinjau kurva Elbow, Silhouette Score, Davies-Bouldin, Calinski-Harabasz, Heatmap Z-Score, serta Snake Plot untuk K = 3.",
            },
            {
                "icon": "users",
                "title": "Profil 3 Segmen",
                "desc": "Bandingkan nilai asli 7 fitur antar segmen lewat grafik batang interaktif dan pratinjau 50 baris pertama data pelanggan.",
            },
            {
                "icon": "sliders",
                "title": "Strategi & Simulasi Prediksi",
                "desc": "Lihat rekomendasi aksi per segmen dan uji input Monetary, Discount, Margin, serta Latency untuk memprediksi segmen terdekat.",
            },
        ],
    },
]


def _onboard_prev():
    st.session_state.onboarding_step = max(0, st.session_state.onboarding_step - 1)


def _onboard_next():
    if st.session_state.onboarding_step < len(ONBOARDING_STEPS) - 1:
        st.session_state.onboarding_step += 1


@st.dialog("Panduan Dashboard Segmentasi Pelanggan", width="large")
def show_onboarding_dialog():
    step_idx = st.session_state.onboarding_step
    total_steps = len(ONBOARDING_STEPS)
    step = ONBOARDING_STEPS[step_idx]

    # Header Modal: Progress indicator (tombol X bawaan dialog digunakan untuk close)
    st.markdown(
        f"""
        <div class="onboard-progress-row">
            <span class="onboard-step-badge">{step["badge"]}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.progress((step_idx + 1) / total_steps)

    # Main Content: Eyebrow + Bold Title + Lead + 3-Column Feature Cards
    cards_html = ""
    for c in step["cards"]:
        cards_html += (
            f'<div class="onboard-feature-card">'
            f'  <div class="onboard-feature-icon">{SVG_ICONS[c["icon"]]}</div>'
            f'  <div class="onboard-feature-title">{html.escape(c["title"])}</div>'
            f'  <div class="onboard-feature-desc">{html.escape(c["desc"])}</div>'
            f'</div>'
        )

    st.markdown(
        f"""
        <div class="onboard-eyebrow">{step["eyebrow"]}</div>
        <h2 class="onboard-title">{step["title"]}</h2>
        <p class="onboard-lead">{step["lead"]}</p>
        <div class="onboard-grid">{cards_html}</div>
        <div class="onboard-divider"></div>
        """,
        unsafe_allow_html=True,
    )

    # Footer Navigation: Back (left) + Next / Mulai Eksplorasi (right)
    f_left, f_mid, f_right = st.columns([0.22, 0.52, 0.26])
    with f_left:
        st.button(
            "Back",
            icon=":material/arrow_back:",
            key="onboard_back",
            type="secondary",
            disabled=(step_idx == 0),
            on_click=_onboard_prev,
            use_container_width=True,
        )
    with f_right:
        is_last = step_idx == total_steps - 1
        if is_last:
            if st.button(
                "Mulai Eksplorasi",
                icon=":material/check:",
                key="onboard_finish",
                type="primary",
                use_container_width=True,
            ):
                st.session_state.show_onboarding = False
                st.rerun()
        else:
            st.button(
                "Next",
                icon=":material/arrow_forward:",
                key="onboard_next",
                type="primary",
                on_click=_onboard_next,
                use_container_width=True,
            )


# ==========================================
# 4. NAVIGATION STATE & SIDEBAR
# ==========================================
NAV_ITEMS = [
    ("overview", ":material/dashboard:", "Overview & Multi-Kanal"),
    ("eval", ":material/analytics:", "Evaluasi K-Means++"),
    ("profile", ":material/group:", "Profil 3 Segmen"),
    ("strategy", ":material/insights:", "Strategi & Simulasi"),
]

if "active_page" not in st.session_state:
    st.session_state.active_page = "overview"
if "onboarding_step" not in st.session_state:
    st.session_state.onboarding_step = 0
if "show_onboarding" not in st.session_state:
    st.session_state.show_onboarding = True

if st.session_state.show_onboarding:
    st.session_state.show_onboarding = False
    show_onboarding_dialog()

with st.sidebar:
    st.markdown(
        f"""
        <div class="sidebar-brand">
            <div class="sidebar-logo">{SVG_ICONS["brand"]}</div>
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
            label,
            icon=icon,
            key=f"nav_{key}",
            type="primary" if is_active else "secondary",
            use_container_width=True,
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

    st.caption(f"Dataset aktif: `{data_source_label}`")

    st.markdown(
        f"""
        <div class="sidebar-status-card">
            <div class="sidebar-status-title">{SVG_ICONS["sparkles"]} Model Optimal: K = 3</div>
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

h_left, h_right = st.columns([0.46, 0.54])
with h_left:
    st.markdown(
        f"""
        <div style="margin-bottom: 6px;">
            <div style="font-size: 24px; font-weight: 800; color: var(--text-primary); letter-spacing: -0.02em;">{cur_title}</div>
            <div style="font-size: 13px; color: var(--text-muted); margin-top: 2px;">{cur_sub}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with h_right:
    b_theme, b_guide, b_export, b_sim = st.columns([0.24, 0.22, 0.27, 0.27])
    with b_theme:
        theme_label = "Light" if is_dark else "Dark"
        theme_icon = ":material/light_mode:" if is_dark else ":material/dark_mode:"
        if st.button(theme_label, icon=theme_icon, key="toggle_theme_btn", use_container_width=True):
            st.session_state.theme_mode = "light" if is_dark else "dark"
            st.rerun()
    with b_guide:
        if st.button("Panduan", icon=":material/help_outline:", key="open_guide_btn", use_container_width=True):
            st.session_state.onboarding_step = 0
            st.session_state.show_onboarding = True
            st.rerun()
    with b_export:
        st.download_button(
            "Export CSV",
            icon=":material/download:",
            data=segment_profile.to_csv(index=False).encode("utf-8"),
            file_name="segment_profile_k3.csv",
            mime="text/csv",
            use_container_width=True,
        )
    with b_sim:
        if st.button("Simulasi", icon=":material/tune:", type="primary", use_container_width=True):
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

        # Row 2: Hero Light Chart Card
        with st.container(border=True):
            ch_top_l, ch_top_r = st.columns([0.52, 0.48])
            with ch_top_l:
                st.markdown(
                    """
                    <div style="font-size: 13px; color: var(--text-secondary); font-weight: 500;">Distribusi Performa Segmen</div>
                    <div style="font-size: 26px; font-weight: 700; color: var(--text-primary); font-variant-numeric: tabular-nums; margin-top: 2px;">
                        $26,245,725 <span style="font-size: 12px; color: var(--accent-orange-light); font-weight: 600;">· Champions 62.16%</span>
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
                    T["accent"] if s == "Completed" else T["bar_muted"]
                    for s in df_plot["order_status"]
                ]
                fig_hero = go.Figure(
                    go.Bar(
                        x=df_plot["order_status"],
                        y=df_plot["jumlah"],
                        marker=dict(color=colors, line=dict(color=T["bar_line"], width=1)),
                        marker_cornerradius=10,
                        text=[f"{v:,}" for v in df_plot["jumlah"]],
                        textposition="outside",
                        textfont=dict(color=T["text_primary"], size=11.5),
                    )
                )
                style_plotly_theme(fig_hero, height=285, show_legend=False, y_title="Jumlah Order")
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
                    T["accent"] if seg == "Champions (High-Value)" else T["bar_muted"]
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
                        marker=dict(color=colors, line=dict(color=T["bar_line"], width=1)),
                        marker_cornerradius=12,
                        width=0.44,
                        text=text_vals,
                        textposition="outside",
                        textfont=dict(color=T["text_primary"], size=12),
                    )
                )
                style_plotly_theme(fig_hero, height=285, show_legend=False, y_title=y_lbl)
                fig_hero.update_yaxes(range=[0, df_plot[y_col].max() * 1.22])

            st.plotly_chart(fig_hero, width="stretch")

        st.markdown(
            f"""
            <div class="insight-strip">
                <span class="insight-icon">{SVG_ICONS["info"]}</span>
                <div>
                    <b>Insight Utama:</b> Segmen <b>Champions (High-Value)</b> hanya berjumlah <b>34.01%</b> dari total pelanggan,
                    namun menyumbang <b>62.16%</b> dari total revenue — dengan rata-rata belanja (<b>$98.31</b>) lebih dari <b>3× lipat</b> segmen lain ($30.69 – $31.00).
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)

        # Row 3: Bottom Light Customer Explorer Table
        with st.container(border=True):
            t_col1, t_col2, t_col3 = st.columns([0.44, 0.30, 0.26])
            with t_col1:
                search_q = st.text_input(
                    "Cari Customer ID",
                    placeholder="Cari Customer ID (mis. CUS-0005M)...",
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
                    rows_html = "<tr><td colspan='5' style='text-align:center;color:var(--text-muted);'>Tidak ada data yang cocok dengan filter.</td></tr>"

                st.markdown(
                    f"""
                    <div style="display:flex;justify-content:space-between;align-items:center;margin:6px 0 2px 0;">
                        <span style="font-size:13px;font-weight:600;color:var(--text-primary);">Sampel Data Pelanggan</span>
                        <span style="font-size:11.5px;color:var(--text-muted);">Menampilkan {len(top_rows)} dari {len(df_view):,} baris</span>
                    </div>
                    <div class="theme-table-wrap">
                        <table class="theme-table">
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

    # Right Summary Rail
    with right_col:
        # 1. Hero Card (Orange Accent)
        st.markdown(
            """
            <div class="hero-card">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                    <span class="hero-tag">Top Revenue Segment</span>
                    <span style="font-size:12px;color:var(--text-secondary);font-weight:600;">K = 3</span>
                </div>
                <div style="margin:14px 0 8px 0;">
                    <span class="hero-chip"></span>
                </div>
                <div class="hero-main-val">62.16%</div>
                <div class="hero-sub">Champions (High-Value) Revenue Share</div>
                <div class="hero-footer">
                    <div>
                        <div style="font-size:10.5px;color:var(--text-muted);">Avg Monetary</div>
                        <div style="font-size:14px;font-weight:700;color:var(--text-primary);">$98.31</div>
                    </div>
                    <div>
                        <div style="font-size:10.5px;color:var(--text-muted);">Pelanggan</div>
                        <div style="font-size:14px;font-weight:700;color:var(--text-primary);">165,950</div>
                    </div>
                    <div style="text-align:right;">
                        <span class="kpi-pill pill-orange">VIP Tier</span>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # 2. Segmented Share Breakdown
        with st.container(border=True):
            st.markdown(
                """
                <div style="font-size:12.5px;color:var(--text-secondary);font-weight:500;">Segment Revenue Share</div>
                <div style="font-size:21px;font-weight:700;color:var(--text-primary);margin-top:2px;font-variant-numeric:tabular-nums;">
                    $26.25M <span style="font-size:12px;font-weight:400;color:var(--text-muted);">dari 487,951 pelanggan</span>
                </div>
                <div style="font-size:11.5px;color:var(--text-muted);margin-top:10px;">Proporsi Kontribusi Segmen</div>
                <div class="seg-bar-wrap">
                    <div class="seg-bar-part" style="width:62.16%;background:linear-gradient(90deg,#FF6B00,#EA580C);"></div>
                    <div class="seg-bar-part" style="width:19.05%;background:#EF4444;"></div>
                    <div class="seg-bar-part" style="width:18.79%;background:#38BDF8;"></div>
                </div>
                <div class="seg-legend-grid">
                    <div class="seg-legend-item"><span class="seg-dot" style="background:#FF6B00;"></span>Champions (62.2%)</div>
                    <div class="seg-legend-item"><span class="seg-dot" style="background:#EF4444;"></span>At-Risk (19.1%)</div>
                    <div class="seg-legend-item"><span class="seg-dot" style="background:#38BDF8;"></span>Potential (18.8%)</div>
                    <div class="seg-legend-item"><span class="seg-dot" style="background:#64748B;"></span>Silhouette (0.14)</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)

        # 3. Multi-Kanal List Card
        with st.container(border=True):
            st.markdown(
                '<div style="font-size:14px;font-weight:600;color:var(--text-primary);margin-bottom:10px;">Performa Multi-Kanal</div>',
                unsafe_allow_html=True,
            )
            icons = {
                "Tablet": SVG_ICONS["tablet"],
                "Mobile": SVG_ICONS["mobile"],
                "Desktop": SVG_ICONS["desktop"],
            }
            for _, ch in channel_df.iterrows():
                dev = html.escape(str(ch["device_type"]))
                ic = icons.get(ch["device_type"], SVG_ICONS["cart"])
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

            # Mini Donut for Channel Share inside the same card
            fig_ch = px.pie(
                channel_df,
                names="device_type",
                values="revenue",
                hole=0.62,
                color="device_type",
                color_discrete_map={"Tablet": T["accent"], "Mobile": "#38BDF8", "Desktop": "#64748B"},
            )
            fig_ch.update_traces(textinfo="percent", textfont=dict(color="#FFFFFF", size=11))
            style_plotly_theme(fig_ch, height=195, show_legend=True)
            fig_ch.update_layout(margin=dict(l=4, r=4, t=24, b=4))
            st.plotly_chart(fig_ch, width="stretch")


# ==========================================
# 7. PAGE 2: EVALUASI K-MEANS++
# ==========================================
elif st.session_state.active_page == "eval":
    st.markdown(
        f"""
        <div class="insight-strip">
            <span class="insight-icon">{SVG_ICONS["info"]}</span>
            <div>
                Evaluasi dilakukan pada sampel <b>20,000 pelanggan</b> menggunakan 4 metrik:
                <b>Elbow (Inertia)</b>, <b>Silhouette Score</b>, <b>Davies-Bouldin Index</b>, dan <b>Calinski-Harabasz Index</b>.
                Pada rentang bisnis yang mudah diinterpretasikan (<code>K = 3–6</code>), <b>K = 3</b> dipilih karena memiliki Silhouette Score tertinggi (<b>0.1449</b>).
            </div>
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
            ("inertia", 1, 1, T["accent"]),
            ("silhouette", 1, 2, "#38BDF8"),
            ("davies_bouldin", 2, 1, "#EF4444"),
            ("calinski_harabasz", 2, 2, "#22C55E"),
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
                        color=[T["k3_fill"] if kv == 3 else clr for kv in k_eval["k"]],
                        line=dict(color=clr, width=2.5 if any(kv == 3 for kv in k_eval["k"]) else 2),
                    ),
                    name=col_name,
                ),
                row=r,
                col=c,
            )
            fig_eval.add_vline(x=3, line_dash="dash", line_color="rgba(255, 107, 0, 0.45)", row=r, col=c)

        style_plotly_theme(fig_eval, height=500, show_legend=False)
        fig_eval.update_annotations(font=dict(color=T["text_primary"], size=13))
        st.plotly_chart(fig_eval, width="stretch")

        with st.expander("Lihat Tabel Metrik Evaluasi K = 2..10", icon=":material/table_chart:"):
            st.dataframe(k_eval, width="stretch", hide_index=True)

    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

    with st.container(border=True):
        z_matrix = centroid_std.set_index("segment")[FEATURES]
        fig_hm = px.imshow(
            z_matrix,
            text_auto=".2f",
            color_continuous_scale=["#EF4444", T["hm_mid"], T["accent"]],
            color_continuous_midpoint=0,
            aspect="auto",
            title="Heatmap Centroid Klaster (Z-Score)",
        )
        style_plotly_theme(fig_hm, height=340, show_legend=False)
        fig_hm.update_traces(textfont=dict(size=12, color=T["text_primary"]))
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
        fig_snake.add_hline(y=0, line_dash="dash", line_color=T["hline"])
        style_plotly_theme(fig_snake, height=380, show_legend=True)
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
                        color=[SEGMENT_COLORS.get(s, "#64748B") for s in filtered_prof["segment"]],
                        line=dict(color=T["bar_line"], width=1),
                    ),
                    marker_cornerradius=12,
                    width=0.45,
                    text=[f"{v:.2f}" for v in filtered_prof[feat_choice]],
                    textposition="outside",
                    textfont=dict(color=T["text_primary"], size=12),
                )
            )
            style_plotly_theme(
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
                '<div style="font-size:14px;font-weight:600;color:var(--text-primary);margin-bottom:6px;">Preview Data Pelanggan (50 Baris Pertama)</div>',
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
            f"""
            <div class="strategy-card orange">
                <div class="strategy-title">{SVG_ICONS["award"]} Champions (High-Value)</div>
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
            f"""
            <div class="strategy-card blue">
                <div class="strategy-title">{SVG_ICONS["trending"]} Potential / Need Attention</div>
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
            f"""
            <div class="strategy-card red">
                <div class="strategy-title">{SVG_ICONS["alert"]} At-Risk / Hibernating</div>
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
            f"""
            <div style="display:flex;align-items:center;gap:8px;font-size:17px;font-weight:700;color:var(--text-primary);">
                {SVG_ICONS["sliders"]} Simulasi Prediksi Segmen Pelanggan
            </div>
            <div style="font-size:12.5px;color:var(--text-muted);margin-bottom:14px;margin-top:2px;">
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
                    <span style="color:var(--text-secondary);">Hasil Prediksi Segmen Terdekat:</span>
                    <b style="color:var(--text-primary);font-size:15px;margin-left:6px;">{html.escape(pred_seg)}</b>
                </div>
                <span class="kpi-pill {pred_pill}">Jarak Centroid: {dists[pred_seg]:.2f}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
