"""
Consensus-Sim: Selfish Mining Attack Simulation Package
"""

from .simulation import SelfishMiner, SimulationResult
from .visualize import (
    run_threshold_analysis,
    plot_threshold_analysis,
    generate_threshold_plot
)

__all__ = [
    'SelfishMiner',
    'SimulationResult',
    'run_threshold_analysis',
    'plot_threshold_analysis',
    'generate_threshold_plot',
]

