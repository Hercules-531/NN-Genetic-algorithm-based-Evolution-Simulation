"""
Visualizer Class - Renders the simulation grid using matplotlib.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from typing import Dict, Tuple
import numpy as np


class Visualizer:
    """
    Renders the simulation state as a matplotlib figure.
    
    Displays:
    - Red dots for predators
    - Green dots for prey
    - Blue dots for food
    - Grid lines for clarity
    
    Attributes:
        grid_size (int): Size of the simulation grid
        fig_size (Tuple[int, int]): Figure dimensions
    """
    
    def __init__(self, grid_size: int = 25, fig_size: Tuple[int, int] = (8, 8)):
        """
        Initialize the visualizer.
        
        Args:
            grid_size: Size of the square grid
            fig_size: Figure dimensions (width, height)
        """
        self.grid_size = grid_size
        self.fig_size = fig_size
    
    def render(self, state: Dict) -> plt.Figure:
        """
        Render the current simulation state.
        
        Args:
            state: Dictionary with 'predators', 'prey', 'food', 'generation', 'grid_size'
            
        Returns:
            Matplotlib figure
        """
        fig, ax = plt.subplots(figsize=self.fig_size)
        
        # Set up the grid
        ax.set_xlim(0, state['grid_size'])
        ax.set_ylim(0, state['grid_size'])
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
        
        # Draw food (blue)
        food_positions = [(f[0], f[1]) for f in state['food'] if f[2]]  # f[2] is is_available
        if food_positions:
            food_x = [pos[0] + 0.5 for pos in food_positions]
            food_y = [pos[1] + 0.5 for pos in food_positions]
            ax.scatter(food_x, food_y, c='blue', s=100, marker='o', alpha=0.7, label='Food', zorder=1)
        
        # Draw prey (green)
        prey_positions = [(p[0], p[1]) for p in state['prey'] if p[2]]  # p[2] is is_alive
        if prey_positions:
            prey_x = [pos[0] + 0.5 for pos in prey_positions]
            prey_y = [pos[1] + 0.5 for pos in prey_positions]
            ax.scatter(prey_x, prey_y, c='green', s=150, marker='o', alpha=0.8, label='Prey', zorder=2)
        
        # Draw predators (red)
        predator_positions = [(p[0], p[1]) for p in state['predators'] if p[2]]  # p[2] is is_alive
        if predator_positions:
            pred_x = [pos[0] + 0.5 for pos in predator_positions]
            pred_y = [pos[1] + 0.5 for pos in predator_positions]
            ax.scatter(pred_x, pred_y, c='red', s=200, marker='o', alpha=0.9, label='Predators', zorder=3)
        
        # Styling
        ax.set_title(f"Generation {state['generation']}", fontsize=16, fontweight='bold')
        ax.set_xlabel('X Position', fontsize=12)
        ax.set_ylabel('Y Position', fontsize=12)
        ax.legend(loc='upper right', fontsize=10)
        
        # Invert y-axis so (0,0) is top-left
        ax.invert_yaxis()
        
        plt.tight_layout()
        
        return fig
    
    def render_with_stats(self, state: Dict, stats: Dict) -> plt.Figure:
        """
        Render the grid with additional statistics overlay.
        
        Args:
            state: Simulation state
            stats: Generation statistics
            
        Returns:
            Matplotlib figure
        """
        fig = self.render(state)
        ax = fig.axes[0]
        
        # Add stats text box
        stats_text = (
            f"Predators: {stats['predator_count']}\n"
            f"Prey: {stats['prey_count']}\n"
            f"Food: {stats['food_remaining']}\n"
            f"Kills: {stats['total_kills']}\n"
            f"Food Eaten: {stats['total_food_eaten']}"
        )
        
        ax.text(
            0.02, 0.98, stats_text,
            transform=ax.transAxes,
            fontsize=9,
            verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8)
        )
        
        return fig
