# Consensus-Sim: Selfish Mining Attack Simulation

## Abstract

This research artifact presents a Monte Carlo simulation framework for analyzing selfish mining attacks on Proof-of-Work (PoW) blockchain consensus mechanisms. The simulation demonstrates how strategic block withholding can create misaligned incentives in distributed consensus systems, allowing attackers with minority hashrate to achieve disproportionate revenue relative to their computational contribution.

## Overview

**Consensus-Sim** implements a state machine-based simulation of selfish mining behavior, where an attacker strategically withholds blocks to build a private chain and then releases them to orphan honest miners' blocks. The framework models the race between an attacker and honest nodes using a Markov Chain approach, tracking the relative lead between private and public chains.

### Key Contributions

- **Monte Carlo Simulation**: Implements a probabilistic state machine to model selfish mining dynamics
- **Threshold Analysis**: Identifies the hashrate threshold at which selfish mining becomes profitable
- **Misaligned Incentives Demonstration**: Quantifies how strategic behavior can break the assumed incentive alignment in PoW systems

## Technical Architecture

### State Machine Model

The simulation is modeled utilizing **Bipartite Transition Structures** to map state probabilities. The state space represents the attacker's lead over the honest chain:

- **Lead 0**: No private blocks (attacker publishes immediately)
- **Lead 1**: One block ahead (race condition on honest block discovery)
- **Lead 2+**: Multiple blocks ahead (strategic withholding phase)

Each state transition is governed by:
- **α (alpha)**: Attacker's hashrate fraction (probability attacker finds next block)
- **γ (gamma)**: Network connectivity parameter (probability attacker wins in tie situations)

### Implementation Details

The core simulation logic (`simulation.py`) implements a `SelfishMiner` class that:

1. Tracks the current lead state
2. Simulates block discovery events (attacker vs. honest)
3. Implements strategic publishing behavior:
   - At lead 0: Immediate publication
   - At lead 1: Publication on honest block discovery (race condition)
   - At lead 2+: Strategic withholding with selective publication

The simulation returns **Relative Revenue**, defined as:

```
Relative Revenue = (Attacker Blocks) / (Total Blocks)
```

This metric quantifies the attacker's share of total block rewards, which can exceed their hashrate fraction α when selfish mining is profitable.

## Installation

### Prerequisites

- Python 3.10 or higher
- pip package manager

### Setup

```bash
# Clone or navigate to the project directory
cd consensus-sim

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Single Simulation

Run a single simulation with specified parameters:

```bash
python main.py --alpha 0.3 --gamma 0.5 --rounds 50000
```

**Parameters:**
- `--alpha`: Attacker's hashrate fraction (0.0 to 1.0)
- `--gamma`: Network connectivity parameter (default: 0.5)
- `--rounds`: Number of simulation rounds (default: 10000)
- `--seed`: Random seed for reproducibility (optional)

### Threshold Analysis

Generate a threshold analysis plot across a range of alpha values:

```bash
python main.py --threshold --alpha-max 0.5 --points 50 --rounds 10000
```

This generates `threshold_analysis.png` showing:
- Simulated selfish mining revenue curve
- Honest mining baseline (y = α)
- Profitability threshold region

**Additional Parameters:**
- `--alpha-max`: Maximum alpha to test (default: 0.5)
- `--points`: Number of alpha values to test (default: 50)
- `--output`: Output file path (default: threshold_analysis.png)

## Results and Interpretation

### Misaligned Incentives in Distributed Consensus

The simulation demonstrates a fundamental misalignment in PoW incentive structures:

1. **Below Threshold**: When attacker hashrate is below the profitability threshold, honest mining yields higher expected revenue.

2. **Above Threshold**: Selfish mining becomes profitable, allowing attackers to extract revenue exceeding their computational contribution.

3. **Network Effects**: The γ parameter (network connectivity) influences the threshold, demonstrating how network topology affects attack viability.

### Expected Observations

- **Threshold Location**: Selfish mining typically becomes profitable around α ≈ 0.25-0.33 (depending on γ)
- **Revenue Curve**: The relative revenue curve lies above the honest baseline (y = α) above the threshold
- **Convergence**: At α = 0.5, the attacker controls the majority and can achieve near-total revenue

## Project Structure

```
consensus-sim/
├── src/
│   ├── simulation.py    # Core Markov Chain / State Machine logic
│   └── visualize.py     # Matplotlib visualization functions
├── main.py              # CLI entry point
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Methodology

### Monte Carlo Approach

The simulation uses Monte Carlo methods to estimate expected revenue through repeated random sampling:

1. **State Initialization**: Start at lead 0 (no private chain)
2. **Event Simulation**: For each round, sample who finds the next block (α vs. 1-α)
3. **State Transitions**: Update lead based on discovery and publishing strategy
4. **Revenue Tracking**: Count attacker blocks that make it into the canonical chain
5. **Aggregation**: Compute relative revenue after N rounds

### Validation

The simulation can be validated against theoretical results from the selfish mining literature, which predicts revenue curves based on α and γ parameters. The Monte Carlo approach provides empirical confirmation of these theoretical models.

## Limitations and Future Work

### Current Limitations

- Fixed maximum lead tracking (configurable but finite)
- Simplified network model (single γ parameter)
- No consideration of difficulty adjustments
- Assumes constant hashrate throughout simulation

### Potential Extensions

- **Adaptive Strategies**: Model dynamic strategy switching
- **Multi-Attacker Scenarios**: Extend to collusion and multiple strategic miners
- **Network Topology**: More sophisticated network connectivity models
- **Difficulty Dynamics**: Incorporate difficulty adjustment mechanisms
- **Alternative Consensus**: Extend framework to Proof-of-Stake variants

## References

This simulation is based on the selfish mining attack described in:

- Eyal, I., & Sirer, E. G. (2014). "Majority is not enough: Bitcoin mining is vulnerable." *Communications of the ACM*, 61(7), 95-102.

The implementation demonstrates the core attack mechanism and provides a framework for analyzing incentive misalignments in distributed consensus systems.

## License

This research artifact is provided for educational and research purposes.

## Author

Senior Research Engineer - Consensus Mechanisms & Distributed Systems

# consensus-sim

