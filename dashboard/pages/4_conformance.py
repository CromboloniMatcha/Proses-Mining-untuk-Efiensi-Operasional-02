"""
dashboard/pages/4_conformance.py
=================================
Halaman Conformance Checking.
"""
import sys, json
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent.parent))

import streamlit as st
import plotly.graph_objects as go
from config.settings import EXPORTS_DIR

st.set_page_config(page_title="Conformance", page_icon="✅", layout="wide")
st.title("✅ Conformance Checking")

result_file = EXPORTS_DIR / "conformance_results.json"

if result_file.exists():
    results = json.loads(result_file.read_text())

    c1, c2, c3 = st.columns(3)
    c1.metric("Fitness",   f"{results['fitness']:.4f}",   "target ≥ 0.80")
    c2.metric("Precision", f"{results['precision']:.4f}", "target ≥ 0.70")
    c3.metric("F-Measure", f"{results['f_measure']:.4f}", "target ≥ 0.75")

    # Gauge chart F-Measure
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=results["f_measure"],
        title={"text": "F-Measure (Fitness × Precision)"},
        gauge={
            "axis": {"range": [0, 1]},
            "bar":  {"color": "#00d4ff"},
            "steps": [
                {"range": [0, 0.5],  "color": "#ef4444"},
                {"range": [0.5, 0.75], "color": "#f59e0b"},
                {"range": [0.75, 1],  "color": "#10b981"},
            ],
            "threshold": {"line": {"color": "white", "width": 2}, "value": 0.75}
        }
    ))
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("⏳ Jalankan notebook 04_conformance_checking.ipynb terlebih dahulu.\n\n"
            "Notebook tersebut akan menyimpan hasil ke `data/exports/conformance_results.json`.")
