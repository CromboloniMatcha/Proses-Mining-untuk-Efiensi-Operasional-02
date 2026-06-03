"""
src/bottleneck.py
=================
Bottleneck Analysis — identifikasi aktivitas yang menyebabkan
keterlambatan dalam proses berdasarkan waiting time & service time.
"""

import pandas as pd
import numpy as np
from loguru import logger


class BottleneckAnalyzer:
    """
    Analisis bottleneck pada event log berbasis DataFrame.

    Parameters
    ----------
    df : pd.DataFrame
        Event log dalam format DataFrame (hasil preprocessing).
        Kolom wajib: case_id, activity, timestamp
    case_id_col   : str
    activity_col  : str
    timestamp_col : str
    """

    def __init__(self, df: pd.DataFrame,
                 case_id_col: str   = "case:concept:name",
                 activity_col: str  = "concept:name",
                 timestamp_col: str = "time:timestamp"):
        self.df             = df.copy()
        self.case_id_col    = case_id_col
        self.activity_col   = activity_col
        self.timestamp_col  = timestamp_col
        self._bottleneck_df = None
        logger.info(f"BottleneckAnalyzer initialized. Rows: {len(df):,}")

    # ----------------------------------------------------------
    # THROUGHPUT TIME
    # ----------------------------------------------------------
    def compute_throughput_time(self) -> pd.DataFrame:
        """
        Hitung total throughput time per case (waktu mulai → selesai).
        Return DataFrame dengan kolom: case_id, start_time, end_time, throughput_days
        """
        logger.info("Computing throughput time per case...")
        agg = self.df.groupby(self.case_id_col)[self.timestamp_col].agg(
            start_time="min",
            end_time="max"
        ).reset_index()
        agg["throughput_seconds"] = (
            agg["end_time"] - agg["start_time"]
        ).dt.total_seconds()
        agg["throughput_days"] = agg["throughput_seconds"] / 86400
        return agg

    # ----------------------------------------------------------
    # WAITING TIME PER ACTIVITY TRANSITION
    # ----------------------------------------------------------
    def compute_waiting_time(self) -> pd.DataFrame:
        """
        Hitung waiting time antar aktivitas dalam satu case.
        Return DataFrame dengan kolom:
            case_id, from_activity, to_activity,
            waiting_seconds, waiting_hours
        """
        logger.info("Computing waiting time between activities...")
        df_sorted = self.df.sort_values(
            [self.case_id_col, self.timestamp_col]
        ).copy()

        df_sorted["next_activity"]  = df_sorted.groupby(
            self.case_id_col)[self.activity_col].shift(-1)
        df_sorted["next_timestamp"] = df_sorted.groupby(
            self.case_id_col)[self.timestamp_col].shift(-1)

        df_sorted = df_sorted.dropna(subset=["next_activity", "next_timestamp"])
        df_sorted["waiting_seconds"] = (
            df_sorted["next_timestamp"] - df_sorted[self.timestamp_col]
        ).dt.total_seconds()
        df_sorted["waiting_hours"] = df_sorted["waiting_seconds"] / 3600

        result = df_sorted[[
            self.case_id_col,
            self.activity_col, "next_activity",
            "waiting_seconds", "waiting_hours"
        ]].rename(columns={
            self.activity_col: "from_activity",
            "next_activity": "to_activity"
        })
        return result

    # ----------------------------------------------------------
    # BOTTLENECK IDENTIFICATION
    # ----------------------------------------------------------
    def identify_bottlenecks(self, threshold_hours: float = 24.0) -> pd.DataFrame:
        """
        Identifikasi bottleneck: aktivitas dengan median waiting time
        tertinggi di atas threshold.

        Parameters
        ----------
        threshold_hours : float
            Aktivitas dengan median waiting time > threshold ini
            diklasifikasikan sebagai bottleneck.

        Returns
        -------
        pd.DataFrame dengan kolom:
            activity, median_wait_hours, mean_wait_hours,
            max_wait_hours, count, is_bottleneck
        """
        logger.info(f"Identifying bottlenecks (threshold={threshold_hours}h)...")
        waiting = self.compute_waiting_time()

        stats = waiting.groupby("from_activity")["waiting_hours"].agg(
            median_wait_hours="median",
            mean_wait_hours="mean",
            max_wait_hours="max",
            std_wait_hours="std",
            count="count"
        ).reset_index().rename(columns={"from_activity": "activity"})

        stats["is_bottleneck"] = stats["median_wait_hours"] >= threshold_hours
        stats = stats.sort_values("median_wait_hours", ascending=False)

        self._bottleneck_df = stats
        n_bn = stats["is_bottleneck"].sum()
        logger.success(f"Bottleneck teridentifikasi: {n_bn} aktivitas")
        return stats

    def get_top_bottlenecks(self, n: int = 10) -> pd.DataFrame:
        """Return top-N aktivitas paling lambat."""
        if self._bottleneck_df is None:
            self.identify_bottlenecks()
        return self._bottleneck_df.head(n)

    def print_summary(self):
        """Print ringkasan bottleneck."""
        df = self.get_top_bottlenecks(10)
        print("=" * 60)
        print("  TOP 10 BOTTLENECK ACTIVITIES")
        print("=" * 60)
        print(df[["activity", "median_wait_hours", "count", "is_bottleneck"]]
              .to_string(index=False))
        print("=" * 60)
