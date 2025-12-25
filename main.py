"""
Main CLI Entry Point for Consensus Simulation

Provides command-line interface to run selfish mining simulations and generate
visualizations.
"""

import argparse
import sys
from typing import Optional
from src.simulation import SelfishMiner
from src.visualize import generate_threshold_plot


def main() -> None:
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Monte Carlo simulation of selfish mining attacks on PoW blockchains",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run threshold analysis with default parameters
  python main.py --threshold

  # Run single simulation
  python main.py --alpha 0.3 --gamma 0.5 --rounds 50000

  # Custom threshold analysis
  python main.py --threshold --alpha-max 0.4 --points 100 --rounds 20000
        """
    )
    
    # Simulation parameters
    parser.add_argument(
        '--alpha',
        type=float,
        help='Attacker hashrate fraction (0.0 to 1.0)'
    )
    parser.add_argument(
        '--gamma',
        type=float,
        default=0.5,
        help='Network connectivity parameter (default: 0.5)'
    )
    parser.add_argument(
        '--rounds',
        type=int,
        default=10000,
        help='Number of simulation rounds (default: 10000)'
    )
    parser.add_argument(
        '--seed',
        type=int,
        default=None,
        help='Random seed for reproducibility'
    )
    
    # Threshold analysis parameters
    parser.add_argument(
        '--threshold',
        action='store_true',
        help='Run threshold analysis across alpha range'
    )
    parser.add_argument(
        '--alpha-max',
        type=float,
        default=0.5,
        help='Maximum alpha for threshold analysis (default: 0.5)'
    )
    parser.add_argument(
        '--points',
        type=int,
        default=50,
        help='Number of alpha points to test (default: 50)'
    )
    parser.add_argument(
        '--output',
        type=str,
        default='threshold_analysis.png',
        help='Output path for threshold plot (default: threshold_analysis.png)'
    )
    
    args = parser.parse_args()
    
    # Validate arguments
    if args.alpha is not None and not 0.0 <= args.alpha <= 1.0:
        print("Error: alpha must be between 0.0 and 1.0", file=sys.stderr)
        sys.exit(1)
    
    if not 0.0 <= args.gamma <= 1.0:
        print("Error: gamma must be between 0.0 and 1.0", file=sys.stderr)
        sys.exit(1)
    
    if args.threshold:
        # Run threshold analysis
        print("=" * 60)
        print("Running Selfish Mining Threshold Analysis")
        print("=" * 60)
        generate_threshold_plot(
            alpha_range=(0.0, args.alpha_max),
            num_points=args.points,
            gamma=args.gamma,
            num_rounds=args.rounds,
            output_path=args.output,
            random_seed=args.seed
        )
        print("\nAnalysis complete!")
    
    elif args.alpha is not None:
        # Run single simulation
        print("=" * 60)
        print("Running Single Selfish Mining Simulation")
        print("=" * 60)
        print(f"Parameters:")
        print(f"  Alpha (attacker hashrate): {args.alpha}")
        print(f"  Gamma (network connectivity): {args.gamma}")
        print(f"  Simulation rounds: {args.rounds}")
        print()
        
        miner = SelfishMiner(alpha=args.alpha, gamma=args.gamma)
        result = miner.simulate(num_rounds=args.rounds, random_seed=args.seed)
        
        print("Results:")
        print(f"  Attacker blocks: {result.attacker_blocks}")
        print(f"  Honest blocks: {result.honest_blocks}")
        print(f"  Total blocks: {result.total_blocks}")
        print(f"  Relative revenue: {result.relative_revenue:.6f}")
        print(f"  Honest baseline: {args.alpha:.6f}")
        print(f"  Revenue advantage: {result.relative_revenue - args.alpha:.6f}")
    
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()

