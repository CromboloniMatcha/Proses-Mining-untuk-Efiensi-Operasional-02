"""
dashboard/utils/data_loader.py
===============================
Fungsi load data dengan Streamlit caching agar tidak reload setiap render.
"""

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent.parent))

import pandas as pd
import pm4py
import streamlit as st
from config.settings import EVENTLOG_PARQUET, EVENTLOG_CSV, XES_FILE_PATH
from loguru import logger


@st.cache_data(show_spinner="Memuat event log...")
def load_event_log_df() -> pd.DataFrame:
    """Load processed event log dari Parquet (cepat) atau CSV (fallback)."""
    if EVENTLOG_PARQUET.exists():
        logger.info(f"Loading from parquet: {EVENTLOG_PARQUET}")
        return pd.read_parquet(EVENTLOG_PARQUET)
    elif EVENTLOG_CSV.exists():
        logger.info(f"Loading from CSV: {EVENTLOG_CSV}")
        df = pd.read_csv(EVENTLOG_CSV)
        df["time:timestamp"] = pd.to_datetime(df["time:timestamp"], utc=True)
        return df
    else:
        st.error("❌ Data belum tersedia. Jalankan notebook preprocessing terlebih dahulu.")
        st.stop()


@st.cache_data(show_spinner="Memuat PM4PY event log...")
def load_pm4py_log():
    """Load raw XES sebagai PM4PY EventLog object."""
    if not XES_FILE_PATH.exists():
        st.error(f"❌ File XES tidak ditemukan: {XES_FILE_PATH}")
        st.stop()
    return pm4py.read_xes(str(XES_FILE_PATH))
