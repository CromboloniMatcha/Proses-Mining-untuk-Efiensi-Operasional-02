"""
src/process_miner.py
====================
Wrapper untuk Process Discovery menggunakan PM4PY.
Mendukung Alpha Miner dan Inductive Miner.

Cara pakai:
    from src.process_miner import ProcessMiner
    pm = ProcessMiner(event_log)
    pm.discover(method="inductive")
    pm.visualize()
"""

import pm4py
from pm4py.algo.discovery.alpha import algorithm as alpha_miner
from pm4py.algo.discovery.inductive import algorithm as inductive_miner
from pm4py.visualization.petri_net import visualizer as pn_visualizer
from pm4py.visualization.dfg import visualizer as dfg_visualizer
from pm4py.objects.conversion.process_tree import converter as pt_converter
from loguru import logger
from pathlib import Path


class ProcessMiner:
    """
    Wrapper Process Discovery dengan Alpha Miner dan Inductive Miner.

    Attributes
    ----------
    event_log : pm4py EventLog
        Event log yang sudah dipreprocess.
    net : PetriNet
        Hasil Petri Net dari discovery.
    initial_marking : Marking
    final_marking : Marking
    """

    def __init__(self, event_log):
        self.event_log      = event_log
        self.net            = None
        self.initial_marking = None
        self.final_marking  = None
        self.method_used    = None
        logger.info("ProcessMiner initialized.")

    # ----------------------------------------------------------
    # DISCOVERY
    # ----------------------------------------------------------
    def discover(self, method: str = "inductive", noise_threshold: float = 0.2):
        """
        Jalankan process discovery.

        Parameters
        ----------
        method : str
            'alpha'    → Alpha Miner (klasik, sensitif noise)
            'inductive' → Inductive Miner (robust, recommended)
        noise_threshold : float
            Hanya untuk Inductive Miner. Default 0.2
        """
        method = method.lower()
        logger.info(f"Running process discovery: method={method}")

        if method == "alpha":
            self.net, self.initial_marking, self.final_marking = \
                alpha_miner.apply(self.event_log)

        elif method == "inductive":
            self.net, self.initial_marking, self.final_marking = \
                inductive_miner.apply(
                    self.event_log,
                    parameters={
                        inductive_miner.Variants.IM_CLEAN.value.Parameters.NOISE_THRESHOLD:
                        noise_threshold
                    }
                )
        else:
            raise ValueError(f"Method '{method}' tidak dikenal. Pilih 'alpha' atau 'inductive'.")

        self.method_used = method
        logger.success(f"Discovery selesai. Places: {len(self.net.places)}, "
                       f"Transitions: {len(self.net.transitions)}")
        return self

    # ----------------------------------------------------------
    # VISUALISASI
    # ----------------------------------------------------------
    def visualize_petri_net(self, save_path: str = None, show: bool = True):
        """Tampilkan atau simpan Petri Net."""
        self._check_discovered()
        gviz = pn_visualizer.apply(
            self.net, self.initial_marking, self.final_marking
        )
        if save_path:
            pn_visualizer.save(gviz, save_path)
            logger.info(f"Petri Net disimpan ke: {save_path}")
        if show:
            pn_visualizer.view(gviz)
        return gviz

    def visualize_dfg(self, save_path: str = None, show: bool = True):
        """Tampilkan Directly Follows Graph (DFG)."""
        dfg = pm4py.discover_dfg(self.event_log)
        gviz = dfg_visualizer.apply(*dfg)
        if save_path:
            dfg_visualizer.save(gviz, save_path)
            logger.info(f"DFG disimpan ke: {save_path}")
        if show:
            dfg_visualizer.view(gviz)
        return gviz

    # ----------------------------------------------------------
    # STATS
    # ----------------------------------------------------------
    def get_stats(self) -> dict:
        """Return statistik model hasil discovery."""
        self._check_discovered()
        return {
            "method"       : self.method_used,
            "n_places"     : len(self.net.places),
            "n_transitions": len(self.net.transitions),
            "n_arcs"       : len(self.net.arcs),
        }

    # ----------------------------------------------------------
    # INTERNAL
    # ----------------------------------------------------------
    def _check_discovered(self):
        if self.net is None:
            raise RuntimeError("Belum ada model. Jalankan .discover() terlebih dahulu.")
