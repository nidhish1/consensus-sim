"""
Visualization Module for Selfish Mining Analysis

Generates plots comparing simulated selfish mining revenue against theoretical
baselines to demonstrate misaligned incentives in distributed consensus.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import List, Tuple
from .simulation import SelfishMiner


def run_threshold_analysis(
    alpha_range: Tuple[float, float] = (0.0, 0.5),
    num_points: int = 50,
    gamma: float = 0.5,
    num_rounds: int = 10000,
    random_seed: int = None
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Run simulation across a range of alpha values to analyze profitability threshold.
    
    Args:
        alpha_range: Tuple of (min_alpha, max_alpha) to test
        num_points: Number of alpha values to test
        gamma: Network connectivity parameter
        num_rounds: Number of simulation rounds per alpha value
        random_seed: Random seed for reproducibility
        
    Returns:
        Tuple of (alpha_values, relative_revenues) arrays
    """
    alpha_min, alpha_max = alpha_range
    alpha_values = np.linspace(alpha_min, alpha_max, num_points)
    relative_revenues: List[float] = []
    
    print(f"Running threshold analysis for {num_points} alpha values...")
    for i, alpha in enumerate(alpha_values):
        if alpha == 0.0:
            # At alpha=0, attacker has no hashrate, so revenue is 0
            relative_revenues.append(0.0)
        else:
            miner = SelfishMiner(alpha=alpha, gamma=gamma)
            revenue = miner.calculate_relative_revenue(num_rounds, random_seed)
            relative_revenues.append(revenue)
        
        if (i + 1) % 10 == 0:
            print(f"  Progress: {i + 1}/{num_points} alpha values completed")
    
    return alpha_values, np.array(relative_revenues)


def plot_threshold_analysis(
    alpha_values: np.ndarray,
    relative_revenues: np.ndarray,
    output_path: str = "threshold_analysis.png",
    figsize: Tuple[int, int] = (10, 6)
) -> None:
    """
    Generate and save a plot comparing selfish mining revenue to honest mining baseline.
    
    Args:
        alpha_values: Array of alpha (hashrate) values tested
        relative_revenues: Array of corresponding relative revenues
        output_path: Path to save the plot
        figsize: Figure size tuple (width, height)
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    # Plot honest mining baseline (y = x)
    ax.plot(alpha_values, alpha_values, '--', 
            label='Honest Mining Baseline (y = α)', 
            color='gray', linewidth=2, alpha=0.7)
    
    # Plot simulated selfish mining revenue
    ax.plot(alpha_values, relative_revenues, '-', 
            label='Selfish Mining Revenue (Simulated)', 
            color='#2E86AB', linewidth=2.5)
    
    # Highlight the profitability threshold (where selfish > honest)
    threshold_mask = relative_revenues > alpha_values
    if np.any(threshold_mask):
        ax.fill_between(alpha_values, alpha_values, relative_revenues, 
                        where=threshold_mask, alpha=0.3, color='red',
                        label='Profitability Region')
    
    # Add threshold annotation
    threshold_idx = np.where(threshold_mask)[0]
    if len(threshold_idx) > 0:
        first_threshold = alpha_values[threshold_idx[0]]
        ax.axvline(x=first_threshold, color='red', linestyle=':', 
                  alpha=0.5, linewidth=1.5)
        ax.annotate(f'Threshold ≈ {first_threshold:.3f}', 
                   xy=(first_threshold, first_threshold),
                   xytext=(first_threshold + 0.05, first_threshold + 0.05),
                   arrowprops=dict(arrowstyle='->', color='red', alpha=0.7),
                   fontsize=10, color='red')
    
    ax.set_xlabel('Attacker Hashrate (α)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Relative Revenue', fontsize=12, fontweight='bold')
    ax.set_title('Selfish Mining: Revenue vs. Hashrate\n'
                'Demonstrating Misaligned Incentives in Distributed Consensus',
                fontsize=14, fontweight='bold', pad=20)
    ax.legend(loc='upper left', fontsize=10, framealpha=0.9)
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.set_xlim(0, max(alpha_values))
    ax.set_ylim(0, max(max(relative_revenues), max(alpha_values)) * 1.1)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"\nPlot saved to: {output_path}")
    plt.close()


def generate_threshold_plot(
    alpha_range: Tuple[float, float] = (0.0, 0.5),
    num_points: int = 50,
    gamma: float = 0.5,
    num_rounds: int = 10000,
    output_path: str = "threshold_analysis.png",
    random_seed: int = None
) -> None:
    """
    Complete workflow: run analysis and generate plot.
    
    Args:
        alpha_range: Tuple of (min_alpha, max_alpha) to test
        num_points: Number of alpha values to test
        gamma: Network connectivity parameter
        num_rounds: Number of simulation rounds per alpha value
        output_path: Path to save the plot
        random_seed: Random seed for reproducibility
    """
    alpha_values, relative_revenues = run_threshold_analysis(
        alpha_range, num_points, gamma, num_rounds, random_seed
    )
    plot_threshold_analysis(alpha_values, relative_revenues, output_path)

