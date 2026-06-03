# Arsitektur Sistem

## Alur Data

```
[BPI Challenge 2017 .xes]
          │
          ▼
┌─────────────────────┐
│  Notebooks (Jupyter) │
│                     │
│  01_exploration     │  → statistik dasar event log
│  02_preprocessing   │  → filter, clean → .parquet
│  03_discovery       │  → Petri Net, DFG → .png
│  04_conformance     │  → fitness, precision → .json
│  05_bottleneck      │  → waiting time → .csv
│  06_bi_metrics      │  → KPI export
└────────┬────────────┘
         │ (file artifacts: .parquet, .json, .png, .csv)
         ▼
┌─────────────────────┐
│  src/ (Python Modules)│
│  process_miner.py   │  ← dipanggil notebook 03
│  conformance.py     │  ← dipanggil notebook 04
│  bottleneck.py      │  ← dipanggil notebook 05
│  bi_metrics.py      │  ← dipanggil notebook 06 & dashboard
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  dashboard/          │
│  app.py             │  ← Streamlit entry point
│  pages/1_overview   │  ← KPI cards, charts
│  pages/2_process    │  ← tampilkan .png DFG/PN
│  pages/3_bottleneck │  ← interactive bottleneck
│  pages/4_conformance│  ← gauge chart F-measure
└─────────────────────┘
```

## Dependency Antar Notebook

```
01 → 02 → 03 → 04
          ↓
          05 → 06
```

Notebook harus dijalankan **berurutan**. Output tiap notebook
(file .parquet / .json / .png) dikonsumsi oleh notebook/dashboard berikutnya.

## Stack Keputusan

| Komponen | Pilihan | Alasan |
|----------|---------|--------|
| Process Mining | PM4PY | Standard de-facto Python PM |
| Discovery | Inductive Miner | Robust terhadap noise |
| Conformance | Token Replay | Cepat untuk dataset besar |
| Dashboard | Streamlit | Cepat, Python-native |
| Charts | Plotly | Interaktif, export-ready |
| Storage | Parquet | 10× lebih cepat dari CSV |
