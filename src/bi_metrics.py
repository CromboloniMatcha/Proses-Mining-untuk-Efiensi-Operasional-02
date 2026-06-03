"""
src/bi_metrics.py
=================
Business Intelligence Metrics — KPI calculation untuk dashboard.
Menghasilkan angka-angka kunci yang ditampilkan di dashboard.
"""

import pandas as pd
import numpy as np
from loguru import logger


class BIMetrics:
    """
    Kalkulasi KPI untuk Business Intelligence Dashboard.

    Parameters
    ----------
    df : pd.DataFrame
        Event log bersih dalam format DataFrame.
    """

    def __init__(self, df: pd.DataFrame,
                 case_id_col: str   = "case:concept:name",
                 activity_col: str  = "concept:name",
                 timestamp_col: str = "time:timestamp",
                 sla_days: float    = 14.0):
        self.df             = df.copy()
        self.case_id_col    = case_id_col
        self.activity_col   = activity_col
        self.timestamp_col  = timestamp_col
        self.sla_days       = sla_days
        logger.info("BIMetrics initialized.")

    # ----------------------------------------------------------
    # SUMMARY KPIs
    # ----------------------------------------------------------
    def get_summary_kpis(self) -> dict:
        """
        Return dictionary KPI utama untuk header dashboard.
        """
        n_cases     = self.df[self.case_id_col].nunique()
        n_events    = len(self.df)
        n_activities = self.df[self.activity_col].nunique()
        avg_events_per_case = n_events / n_cases if n_cases > 0 else 0

        # Throughput time
        tp = self._throughput_per_case()
        avg_tp_days  = tp["throughput_days"].mean()
        med_tp_days  = tp["throughput_days"].median()
        sla_compliant = (tp["throughput_days"] <= self.sla_days).mean() * 100

        return {
            "total_cases"           : int(n_cases),
            "total_events"          : int(n_events),
            "total_activities"      : int(n_activities),
            "avg_events_per_case"   : round(avg_events_per_case, 1),
            "avg_throughput_days"   : round(avg_tp_days, 2),
            "median_throughput_days": round(med_tp_days, 2),
            "sla_compliance_pct"    : round(sla_compliant, 1),
            "sla_target_days"       : self.sla_days,
        }

    # ----------------------------------------------------------
    # ACTIVITY FREQUENCY
    # ----------------------------------------------------------
    def get_activity_frequency(self) -> pd.DataFrame:
        """Frekuensi setiap aktivitas — untuk bar chart."""
        freq = self.df.groupby(self.activity_col).size().reset_index(name="count")
        freq["pct"] = (freq["count"] / freq["count"].sum() * 100).round(2)
        return freq.sort_values("count", ascending=False)

    # ----------------------------------------------------------
    # THROUGHPUT DISTRIBUTION
    # ----------------------------------------------------------
    def get_throughput_distribution(self) -> pd.DataFrame:
        """Distribusi throughput time per case — untuk histogram."""
        return self._throughput_per_case()

    # ----------------------------------------------------------
    # MONTHLY VOLUME
    # ----------------------------------------------------------
    def get_monthly_volume(self) -> pd.DataFrame:
        """
        Jumlah case yang dimulai per bulan — untuk line chart tren.
        """
        tp = self._throughput_per_case()
        tp["month"] = tp["start_time"].dt.to_period("M").astype(str)
        monthly = tp.groupby("month").size().reset_index(name="n_cases")
        return monthly

    # ----------------------------------------------------------
    # RESOURCE UTILIZATION (jika kolom resource tersedia)
    # ----------------------------------------------------------
    def get_resource_utilization(self, resource_col: str = "org:resource") -> pd.DataFrame:
        """
        Jumlah event per resource — proxy untuk beban kerja.
        """
        if resource_col not in self.df.columns:
            logger.warning(f"Kolom '{resource_col}' tidak ada di DataFrame.")
            return pd.DataFrame()
        util = self.df.groupby(resource_col).size().reset_index(name="n_events")
        return util.sort_values("n_events", ascending=False)

    # ----------------------------------------------------------
    # INTERNAL
    # ----------------------------------------------------------
    def _throughput_per_case(self) -> pd.DataFrame:
        agg = self.df.groupby(self.case_id_col)[self.timestamp_col].agg(
            start_time="min", end_time="max"
        ).reset_index()
        agg["throughput_days"] = (
            agg["end_time"] - agg["start_time"]
        ).dt.total_seconds() / 86400
        return agg
