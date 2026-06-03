"""
dashboard/pages/2_process_map.py
=================================
Halaman Process Map — Visualisasi DFG & Petri Net.
(Diisi saat notebook 03 selesai)
"""
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent.parent))

import streamlit as st
from config.settings import EXPORTS_DIR

st.set_page_config(page_title="Process Map", page_icon="🗺", layout="wide")
st.title("🗺 Process Map")

dfg_img = EXPORTS_DIR / "dfg.png"
pn_img  = EXPORTS_DIR / "petri_net.png"

tab1, tab2 = st.tabs(["Directly Follows Graph (DFG)", "Petri Net"])

with tab1:
    if dfg_img.exists():
        st.image(str(dfg_img), caption="Directly Follows Graph", use_column_width=True)
    else:
        st.info("⏳ Jalankan notebook 03_process_discovery.ipynb untuk generate DFG.")

with tab2:
    if pn_img.exists():
        st.image(str(pn_img), caption="Petri Net", use_column_width=True)
    else:
        st.info("⏳ Jalankan notebook 03_process_discovery.ipynb untuk generate Petri Net.")
