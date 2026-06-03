"""
dashboard/pages/3_bottleneck.py
================================
Halaman Bottleneck Analysis.
"""
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent.parent))

import streamlit as st
import plotly.express as px
from dashboard.utils.data_loader import load_event_log_df
from src.bottleneck import BottleneckAnalyzer

st.set_page_config(page_title="Bottleneck", page_icon="🔴", layout="wide")
st.title("🔴 Bottleneck Analysis")

df = load_event_log_df()

threshold = st.sidebar.slider(
    "Threshold Waiting Time (jam)", min_value=1, max_value=168,
    value=24, step=1, help="Aktivitas dengan median wait ≥ threshold = bottleneck"
)

analyzer = BottleneckAnalyzer(df)
bn_df    = analyzer.identify_bottlenecks(threshold_hours=threshold)

# ── SUMMARY ──────────────────────────────────────────────────
n_bn = bn_df["is_bottleneck"].sum()
c1, c2 = st.columns(2)
c1.metric("Total Aktivitas Dianalisis", len(bn_df))
c2.metric("Aktivitas Bottleneck", int(n_bn),
          delta=f"Threshold: {threshold} jam", delta_color="inverse")

st.divider()

# ── BAR CHART ────────────────────────────────────────────────
st.subheader("Median Waiting Time per Aktivitas")
fig = px.bar(
    bn_df.head(20), x="median_wait_hours", y="activity",
    orientation="h",
    color="is_bottleneck",
    color_discrete_map={True: "#ef4444", False: "#64748b"},
    labels={"median_wait_hours": "Median Waiting Time (jam)", "activity": "Aktivitas"},
)
fig.update_layout(yaxis=dict(autorange="reversed"), height=500, legend_title="Bottleneck")
st.plotly_chart(fig, use_container_width=True)

# ── TABLE ────────────────────────────────────────────────────
st.subheader("Detail Statistik")
st.dataframe(
    bn_df[["activity", "median_wait_hours", "mean_wait_hours",
           "max_wait_hours", "count", "is_bottleneck"]]
    .style.format({"median_wait_hours": "{:.1f}", "mean_wait_hours": "{:.1f}",
                   "max_wait_hours": "{:.1f}"}),
    use_container_width=True
)
