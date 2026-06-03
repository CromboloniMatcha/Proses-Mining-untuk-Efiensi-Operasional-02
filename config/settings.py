"""
config/settings.py
==================
Konfigurasi global project. Semua path, parameter, dan konstanta
dipusatkan di sini agar mudah diubah tanpa menyentuh logika kode.

Cara pakai di notebook / script lain:
    import sys
    sys.path.append('..')   # dari folder notebooks/
    from config.settings import *
"""

import os
from pathlib import Path

# ============================================================
# BASE PATHS
# ============================================================
BASE_DIR    = Path(__file__).resolve().parent.parent
DATA_DIR    = BASE_DIR / "data"
RAW_DIR     = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
EXPORTS_DIR = DATA_DIR / "exports"
REPORTS_DIR = BASE_DIR / "reports"

# ============================================================
# DATASET
# ============================================================
XES_FILENAME    = "BPI_Challenge_2017.xes"
XES_FILE_PATH   = RAW_DIR / XES_FILENAME

# Processed outputs
EVENTLOG_PARQUET    = PROCESSED_DIR / "event_log_clean.parquet"
EVENTLOG_CSV        = PROCESSED_DIR / "event_log_clean.csv"
CASES_CSV           = PROCESSED_DIR / "cases_summary.csv"
ACTIVITIES_CSV      = PROCESSED_DIR / "activities_stats.csv"

# ============================================================
# PROCESS MINING PARAMETERS
# ============================================================

# Noise threshold untuk Inductive Miner (0.0 - 1.0)
# Semakin tinggi = lebih toleran terhadap noise / rare behavior
INDUCTIVE_MINER_NOISE_THRESHOLD = 0.2

# Filter: hanya ambil case dengan trace panjang minimal N event
MIN_TRACE_LENGTH = 3

# Filter: buang aktivitas yang frekuensinya < N (untuk DFG)
MIN_ACTIVITY_FREQ = 10

# Variant filter: ambil top-X% variant paling umum
VARIANT_FILTER_PERCENTAGE = 0.8   # 80% most common variants

# ============================================================
# BOTTLENECK ANALYSIS
# ============================================================

# Threshold waiting time (dalam detik) untuk dikategorikan bottleneck
BOTTLENECK_THRESHOLD_SECONDS = 86400   # 1 hari

# Kolom timestamp dalam event log
TIMESTAMP_COL   = "time:timestamp"
CASE_ID_COL     = "case:concept:name"
ACTIVITY_COL    = "concept:name"
RESOURCE_COL    = "org:resource"

# ============================================================
# BUSINESS INTELLIGENCE METRICS
# ============================================================
# Target SLA (Service Level Agreement) throughput time dalam hari
SLA_TARGET_DAYS = 14

# Kategorisasi case outcome (sesuaikan dengan dataset BPI 2017)
OUTCOME_COLUMN  = "case:REJ_REASON"  # atau sesuaikan
POSITIVE_OUTCOME = "Accepted"
NEGATIVE_OUTCOME = "Declined"

# ============================================================
# DASHBOARD SETTINGS
# ============================================================
DASHBOARD_TITLE     = "Process Mining × BI Dashboard"
DASHBOARD_ICON      = "⛏"
DASHBOARD_LAYOUT    = "wide"
DASHBOARD_THEME     = "dark"

# Warna tema dashboard
COLOR_PRIMARY   = "#00d4ff"
COLOR_SUCCESS   = "#10b981"
COLOR_WARNING   = "#f59e0b"
COLOR_DANGER    = "#ef4444"
COLOR_NEUTRAL   = "#64748b"

# ============================================================
# EXPORT SETTINGS
# ============================================================
PETRI_NET_IMG   = EXPORTS_DIR / "petri_net.png"
DFG_IMG         = EXPORTS_DIR / "dfg.png"
BPMN_IMG        = EXPORTS_DIR / "bpmn.png"
BOTTLENECK_IMG  = EXPORTS_DIR / "bottleneck_heatmap.png"

# ============================================================
# LOGGING
# ============================================================
LOG_LEVEL   = "INFO"
LOG_FORMAT  = "{time:YYYY-MM-DD HH:mm:ss} | {level} | {name}:{line} | {message}"


# ============================================================
# AUTO-CREATE DIRECTORIES (jalankan sekali saat import)
# ============================================================
for _dir in [RAW_DIR, PROCESSED_DIR, EXPORTS_DIR, REPORTS_DIR]:
    _dir.mkdir(parents=True, exist_ok=True)
