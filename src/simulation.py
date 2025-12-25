"""
Selfish Mining Simulation Module

Implements a Monte Carlo simulation of selfish mining attacks on Proof-of-Work
blockchains using a state machine approach to model the race between an attacker
and honest miners.
"""

import numpy as np
from typing import Tuple, Dict
from dataclasses import dataclass


@dataclass
class SimulationResult:
    """Container for simulation results."""
    attacker_blocks: int
    honest_blocks: int
    total_blocks: int
    relative_revenue: float


class SelfishMiner:
    """
    Simulates selfish mining attacks on a Proof-of-Work blockchain.
    
    The simulation models the strategic behavior of an attacker who withholds
    blocks to build a private chain, then releases them strategically to maximize
    revenue through block orphaning.
    
    Attributes:
        alpha: Attacker's hashrate (fraction of total network hashrate)
        gamma: Network connectivity parameter (probability attacker's block
               wins in a tie situation)
        max_lead: Maximum lead to track in the state machine
    """
    
    def __init__(self, alpha: float, gamma: float = 0.5, max_lead: int = 10) -> None:
        """
        Initialize the selfish miner simulation.
        
        Args:
            alpha: Attacker's hashrate fraction (0.0 to 1.0)
            gamma: Network connectivity parameter (0.0 to 1.0)
            max_lead: Maximum lead to track in state machine
        """
        if not 0.0 <= alpha <= 1.0:
            raise ValueError("alpha must be between 0.0 and 1.0")
        if not 0.0 <= gamma <= 1.0:
            raise ValueError("gamma must be between 0.0 and 1.0")
        
        self.alpha = alpha
        self.gamma = gamma
        self.max_lead = max_lead
        self.honest_rate = 1.0 - alpha
    
    def _transition_probabilities(self) -> Dict[Tuple[int, int], float]:
        """
        Calculate transition probabilities for the state machine.
        
        Returns:
            Dictionary mapping (current_state, next_state) -> probability
        """
        transitions: Dict[Tuple[int, int], float] = {}
        
        # From each state, calculate probability of moving to next state
        for lead in range(self.max_lead + 1):
            # Attacker finds block: lead increases by 1 (capped at max_lead)
            next_lead_attack = min(lead + 1, self.max_lead)
            transitions[(lead, next_lead_attack)] = self.alpha
            
            # Honest miners find block
            if lead == 0:
                # At lead 0, honest block means we stay at 0 (attacker publishes)
                transitions[(lead, 0)] = transitions.get((lead, 0), 0.0) + self.honest_rate
            elif lead == 1:
                # At lead 1, honest block creates a race
                # With probability gamma, attacker wins and goes to lead 0
                # With probability (1-gamma), honest wins and attacker goes to lead 0
                transitions[(lead, 0)] = transitions.get((lead, 0), 0.0) + self.honest_rate
            else:
                # At lead >= 2, honest block decreases lead by 1
                next_lead_honest = lead - 1
                transitions[(lead, next_lead_honest)] = (
                    transitions.get((lead, next_lead_honest), 0.0) + self.honest_rate
                )
        
        return transitions
    
    def simulate(self, num_rounds: int = 10000, random_seed: int = None) -> SimulationResult:
        """
        Run Monte Carlo simulation of selfish mining.
        
        Args:
            num_rounds: Number of simulation rounds
            random_seed: Random seed for reproducibility
            
        Returns:
            SimulationResult containing attacker blocks, honest blocks, and revenue
        """
        if random_seed is not None:
            np.random.seed(random_seed)
        
        attacker_blocks = 0
        honest_blocks = 0
        current_lead = 0
        
        for _ in range(num_rounds):
            # Determine who finds the next block
            if np.random.random() < self.alpha:
                # Attacker finds block
                if current_lead == 0:
                    # At lead 0, attacker publishes immediately
                    attacker_blocks += 1
                    current_lead = 0
                elif current_lead == 1:
                    # At lead 1, attacker publishes to match honest chain
                    attacker_blocks += 1
                    current_lead = 0
                else:
                    # At lead >= 2, attacker keeps block private
                    current_lead = min(current_lead + 1, self.max_lead)
                    attacker_blocks += 1
            else:
                # Honest miners find block
                if current_lead == 0:
                    # Honest block is published, attacker has no private chain
                    honest_blocks += 1
                    current_lead = 0
                elif current_lead == 1:
                    # Race condition: attacker publishes to match
                    # With probability gamma, attacker's block wins
                    if np.random.random() < self.gamma:
                        # Attacker wins the race
                        attacker_blocks += 1
                        honest_blocks += 1  # Both blocks are in chain
                    else:
                        # Honest wins, attacker's block is orphaned
                        honest_blocks += 1
                    current_lead = 0
                else:
                    # At lead >= 2, attacker publishes one block to maintain lead
                    # This orphans the honest block
                    attacker_blocks += 1  # Attacker's block is published
                    # Honest block is orphaned (not counted)
                    current_lead = current_lead - 1
        
        total_blocks = attacker_blocks + honest_blocks
        relative_revenue = attacker_blocks / total_blocks if total_blocks > 0 else 0.0
        
        return SimulationResult(
            attacker_blocks=attacker_blocks,
            honest_blocks=honest_blocks,
            total_blocks=total_blocks,
            relative_revenue=relative_revenue
        )
    
    def calculate_relative_revenue(self, num_rounds: int = 10000, 
                                   random_seed: int = None) -> float:
        """
        Convenience method to get just the relative revenue.
        
        Args:
            num_rounds: Number of simulation rounds
            random_seed: Random seed for reproducibility
            
        Returns:
            Relative revenue (attacker blocks / total blocks)
        """
        result = self.simulate(num_rounds, random_seed)
        return result.relative_revenue

