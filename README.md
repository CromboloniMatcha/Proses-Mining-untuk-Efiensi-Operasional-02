# Integrasi Process Mining dengan Business Intelligence
## untuk Efisiensi Operasional Supply Chain

> **Target publikasi:** Scopus Q1/Q2  
> **Dataset:** BPI Challenge 2017 (Loan Application Process)  
> **Stack:** Python · PM4PY · Streamlit · Plotly  

---

## 📋 Deskripsi

Penelitian ini mengintegrasikan **Process Mining** dengan **Business Intelligence (BI)**
untuk mengoptimalkan proses supply chain melalui identifikasi bottleneck dan
analisis ketidaksesuaian proses secara otomatis.

### Kontribusi Utama
- Framework integrasi Process Mining × BI yang novel
- Perbandingan Alpha Miner vs Inductive Miner pada dataset BPI 2017
- Kuantifikasi bottleneck berbasis throughput time & waiting time
- Dashboard BI interaktif real-time menggunakan Streamlit

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Siapkan Dataset
- Download `BPI_Challenge_2017.xes.gz` dari:  
  https://data.4tu.nl/articles/dataset/BPI_Challenge_2017/12696884
- Ekstrak dan simpan di `data/raw/BPI_Challenge_2017.xes`

### 3. Jalankan Notebook (urutan wajib)
```
notebooks/01_data_exploration.ipynb
notebooks/02_preprocessing.ipynb
notebooks/03_process_discovery.ipynb
notebooks/04_conformance_checking.ipynb
notebooks/05_bottleneck_analysis.ipynb
notebooks/06_bi_metrics_export.ipynb
```

### 4. Jalankan Dashboard
```bash
streamlit run dashboard/app.py
```

---

## 📁 Struktur Project

```
process_mining_bi/
├── data/
│   ├── raw/                  ← Dataset original (.xes)
│   ├── processed/            ← Data hasil preprocessing (.parquet / .csv)
│   └── exports/              ← Output model, Petri Net, grafik
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_preprocessing.ipynb
│   ├── 03_process_discovery.ipynb
│   ├── 04_conformance_checking.ipynb
│   ├── 05_bottleneck_analysis.ipynb
│   └── 06_bi_metrics_export.ipynb
├── dashboard/
│   ├── app.py                ← Entry point Streamlit
│   ├── pages/                ← Multi-page dashboard
│   │   ├── 1_overview.py
│   │   ├── 2_process_map.py
│   │   ├── 3_bottleneck.py
│   │   └── 4_conformance.py
│   ├── components/           ← Reusable UI components
│   │   ├── kpi_cards.py
│   │   ├── dfg_chart.py
│   │   └── filters.py
│   └── utils/
│       └── data_loader.py
├── src/
│   ├── __init__.py
│   ├── process_miner.py      ← Alpha & Inductive Miner wrapper
│   ├── bottleneck.py         ← Bottleneck detection logic
│   ├── conformance.py        ← Conformance checking
│   └── bi_metrics.py         ← KPI calculation
├── config/
│   ├── settings.py           ← Global config & paths
│   └── .env.example          ← Template environment variables
├── tests/
│   ├── test_process_miner.py
│   ├── test_bottleneck.py
│   └── test_bi_metrics.py
├── docs/
│   └── architecture.md
├── reports/                  ← Output laporan final
├── requirements.txt
└── README.md
```

---

## 📊 Metodologi

```
Raw Event Log (.xes)
       ↓
  Preprocessing & Filtering
       ↓
  Process Discovery          ← Alpha Miner / Inductive Miner
       ↓                         → Petri Net, DFG, BPMN
  Conformance Checking       ← Token-based Replay / Alignments
       ↓                         → Fitness, Precision, F-measure
  Bottleneck Analysis        ← Waiting Time / Throughput Time
       ↓
  BI Dashboard (Streamlit)   ← KPI Cards, Interactive Charts
```

---

## 👥 Tim Peneliti

| Nama | NIM | Role |
|------|-----|------|
| [Nama 1] | [NIM] | Lead Researcher |
| [Nama 2] | [NIM] | Data Engineer |
| [Nama 3] | [NIM] | BI Developer |

**Pembimbing:** [Nama Dosen]  
**Institusi:** [Nama Universitas]

---

## 📄 Lisensi
MIT License — bebas digunakan untuk keperluan akademik dengan atribusi.
