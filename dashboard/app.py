"""
dashboard/app.py
================
Entry point utama Streamlit Dashboard.
Jalankan dengan: streamlit run dashboard/app.py

Struktur multi-page Streamlit:
    app.py  (home / overview)
    pages/
        1_overview.py
        2_process_map.py
        3_bottleneck.py
        4_conformance.py
"""

import sys
from pathlib import Path
import streamlit as st

# Tambahkan root project ke sys.path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from config.settings import DASHBOARD_TITLE, DASHBOARD_ICON, DASHBOARD_LAYOUT

# ─── PAGE CONFIG ────────────────────────────────────────────
st.set_page_config(
    page_title  = DASHBOARD_TITLE,
    page_icon   = DASHBOARD_ICON,
    layout      = DASHBOARD_LAYOUT,
    initial_sidebar_state = "expanded",
)

# ─── LANDING PAGE ────────────────────────────────────────────
st.title(f"{DASHBOARD_ICON} {DASHBOARD_TITLE}")
st.markdown("""
**Integrasi Process Mining dengan Business Intelligence**  
*untuk Efisiensi Operasional Supply Chain*

---

### 📋 Tentang Project

Dashboard ini merupakan output dari penelitian yang mengintegrasikan
**Process Mining** (PM4PY) dengan **Business Intelligence** untuk
menganalisis dan mengoptimalkan proses bisnis berbasis data event log nyata.

**Dataset:** BPI Challenge 2017 — Loan Application Process  
**Method:** Alpha Miner · Inductive Miner · Conformance Checking · Bottleneck Analysis

---

### 🗂 Navigasi

Gunakan sidebar kiri untuk berpindah halaman:

| Halaman | Deskripsi |
|---------|-----------|
| 📊 **Overview** | KPI utama, statistik event log |
| 🗺 **Process Map** | Petri Net, DFG interaktif |
| 🔴 **Bottleneck** | Identifikasi aktivitas lambat |
| ✅ **Conformance** | Fitness, Precision, F-Measure |

---
""")

st.info("👈 Pilih halaman di sidebar untuk memulai analisis.", icon="ℹ️")
