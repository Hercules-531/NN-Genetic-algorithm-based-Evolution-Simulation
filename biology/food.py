"""
Food Class - Static resource entities for prey to consume.
"""

from typing import Tuple


class Food:
    """
    Food entities that prey can consume for energy.
    
    Attributes:
        x (int): X-coordinate on the grid
        y (int): Y-coordinate on the grid
        energy_value (float): Energy provided when consumed
        is_consumed (bool): Whether this food has been eaten
    """
    
    def __init__(self, x: int, y: int, energy_value: float = 50.0):
        """
        Initialize a food entity.
        
        Args:
            x: X-coordinate
            y: Y-coordinate
            energy_value: Energy provided when consumed
        """
        self.x = x
        self.y = y
        self.energy_value = energy_value
        self.is_consumed = False
    
    def get_position(self) -> Tuple[int, int]:
        """
        Get the current position.
        
        Returns:
            Tuple of (x, y) coordinates
        """
        return (self.x, self.y)
    
    def consume(self) -> float:
        """
        Mark food as consumed and return its energy value.
        
        Returns:
            Energy value of the food
        """
        self.is_consumed = True
        return self.energy_value
    
    def reset(self, x: int, y: int) -> None:
        """
        Reset the food to a new position (for respawning).
        
        Args:
            x: New x-coordinate
            y: New y-coordinate
        """
        self.x = x
        self.y = y
        self.is_consumed = False
    
    def __repr__(self) -> str:
        """String representation of the food."""
        status = "consumed" if self.is_consumed else "available"
        return f"Food(pos=({self.x}, {self.y}), status={status})"
