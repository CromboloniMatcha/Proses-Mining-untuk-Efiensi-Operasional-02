"""
src/conformance.py
==================
Conformance Checking: mengukur seberapa baik event log
sesuai dengan model proses yang ditemukan.

Metrics:
    - Fitness   : seberapa banyak trace yang bisa di-replay
    - Precision : seberapa ketat model (tidak terlalu general)
    - F-measure : harmonic mean fitness × precision
    - Generalization & Simplicity (bonus)
"""

import pm4py
from pm4py.algo.conformance.tokenreplay import algorithm as token_replay
from pm4py.algo.evaluation.precision import algorithm as precision_evaluator
from loguru import logger


class ConformanceChecker:
    """
    Evaluasi kesesuaian event log dengan Petri Net model.

    Parameters
    ----------
    event_log   : pm4py EventLog
    net         : PetriNet hasil ProcessMiner
    im          : Initial marking
    fm          : Final marking
    """

    def __init__(self, event_log, net, im, fm):
        self.event_log  = event_log
        self.net        = net
        self.im         = im
        self.fm         = fm
        self._results   = None
        logger.info("ConformanceChecker initialized.")

    def run_token_replay(self) -> dict:
        """
        Jalankan token-based replay.
        Lebih cepat dari alignments, cocok untuk dataset besar.
        """
        logger.info("Running token-based replay...")
        replayed = token_replay.apply(
            self.event_log, self.net, self.im, self.fm
        )
        fitness = pm4py.fitness_token_based_replay(
            self.event_log, self.net, self.im, self.fm
        )
        precision = precision_evaluator.apply(
            self.event_log, self.net, self.im, self.fm,
            variant=precision_evaluator.Variants.ETCONFORMANCE_TOKEN
        )
        f_measure = self._f_measure(fitness["average_trace_fitness"], precision)

        self._results = {
            "method"                : "token_replay",
            "fitness"               : round(fitness["average_trace_fitness"], 4),
            "log_fitness"           : round(fitness["log_fitness"], 4),
            "precision"             : round(precision, 4),
            "f_measure"             : round(f_measure, 4),
            "n_traces_fit"          : fitness.get("percentage_of_fitting_traces", None),
        }
        logger.success(f"Conformance: fitness={self._results['fitness']}, "
                       f"precision={self._results['precision']}, "
                       f"F={self._results['f_measure']}")
        return self._results

    def get_results(self) -> dict:
        if self._results is None:
            raise RuntimeError("Jalankan run_token_replay() terlebih dahulu.")
        return self._results

    def print_report(self):
        """Print ringkasan hasil conformance checking."""
        r = self.get_results()
        print("=" * 45)
        print("  CONFORMANCE CHECKING REPORT")
        print("=" * 45)
        print(f"  Method    : {r['method']}")
        print(f"  Fitness   : {r['fitness']:.4f}  (target ≥ 0.80)")
        print(f"  Precision : {r['precision']:.4f}  (target ≥ 0.70)")
        print(f"  F-Measure : {r['f_measure']:.4f}  (target ≥ 0.75)")
        print("=" * 45)

    @staticmethod
    def _f_measure(fitness: float, precision: float) -> float:
        if fitness + precision == 0:
            return 0.0
        return 2 * (fitness * precision) / (fitness + precision)
