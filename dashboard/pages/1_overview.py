"""
dashboard/pages/1_overview.py
==============================
Halaman Overview — KPI cards + statistik dasar event log.
"""
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent.parent))

import streamlit as st
import plotly.express as px
from dashboard.utils.data_loader import load_event_log_df
from src.bi_metrics import BIMetrics

st.set_page_config(page_title="Overview", page_icon="📊", layout="wide")
st.title("📊 Overview — KPI & Statistik")

df = load_event_log_df()
metrics = BIMetrics(df)
kpis = metrics.get_summary_kpis()

# ── KPI CARDS ───────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Cases",   f"{kpis['total_cases']:,}")
c2.metric("Total Events",  f"{kpis['total_events']:,}")
c3.metric("Aktivitas Unik", kpis['total_activities'])
c4.metric("SLA Compliance", f"{kpis['sla_compliance_pct']}%",
          delta=f"Target: {kpis['sla_target_days']} hari")

st.divider()

c5, c6 = st.columns(2)
c5.metric("Avg Throughput Time", f"{kpis['avg_throughput_days']} hari")
c6.metric("Median Throughput Time", f"{kpis['median_throughput_days']} hari")

st.divider()

# ── CHARTS ──────────────────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("Frekuensi Aktivitas")
    act_freq = metrics.get_activity_frequency()
    fig = px.bar(act_freq.head(15), x="count", y="concept:name",
                 orientation="h", color="count",
                 color_continuous_scale="Blues",
                 labels={"concept:name": "Aktivitas", "count": "Frekuensi"})
    fig.update_layout(yaxis=dict(autorange="reversed"),
                      coloraxis_showscale=False, height=400)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Tren Volume per Bulan")
    monthly = metrics.get_monthly_volume()
    fig2 = px.line(monthly, x="month", y="n_cases",
                   markers=True,
                   labels={"month": "Bulan", "n_cases": "Jumlah Case"})
    fig2.update_layout(height=400)
    st.plotly_chart(fig2, use_container_width=True)

# ── THROUGHPUT HISTOGRAM ─────────────────────────────────────
st.subheader("Distribusi Throughput Time")
tp_df = metrics.get_throughput_distribution()
fig3 = px.histogram(tp_df, x="throughput_days", nbins=50,
                    labels={"throughput_days": "Throughput Time (hari)"},
                    color_discrete_sequence=["#00d4ff"])
fig3.add_vline(x=kpis["sla_target_days"], line_dash="dash",
               line_color="red", annotation_text="SLA Target")
st.plotly_chart(fig3, use_container_width=True)
