"""
Entity Base Class - Abstract base for all agents in the ecosystem.
"""

from abc import ABC, abstractmethod
from typing import Tuple


class Entity(ABC):
    """
    Abstract base class for all entities (Predator, Prey) in the simulation.
    
    Attributes:
        x (int): X-coordinate on the grid
        y (int): Y-coordinate on the grid
        energy (float): Current energy level (depletes with movement)
        health (float): Current health level
        age (int): Number of steps this entity has survived
        max_energy (float): Maximum energy capacity
        max_health (float): Maximum health capacity
    """
    
    def __init__(self, x: int, y: int, initial_energy: float = 100.0, initial_health: float = 100.0):
        """
        Initialize an entity.
        
        Args:
            x: Initial x-coordinate
            y: Initial y-coordinate
            initial_energy: Starting energy level
            initial_health: Starting health level
        """
        self.x = x
        self.y = y
        self.energy = initial_energy
        self.health = initial_health
        self.age = 0
        self.max_energy = initial_energy
        self.max_health = initial_health
        self.is_alive = True
    
    def move(self, dx: int, dy: int, grid_size: int) -> None:
        """
        Move the entity by the given delta, respecting grid boundaries.
        
        Args:
            dx: Change in x-coordinate (-1, 0, or 1)
            dy: Change in y-coordinate (-1, 0, or 1)
            grid_size: Size of the grid (assumes square grid)
        """
        new_x = max(0, min(grid_size - 1, self.x + dx))
        new_y = max(0, min(grid_size - 1, self.y + dy))
        
        self.x = new_x
        self.y = new_y
        self.age += 1
    
    def get_position(self) -> Tuple[int, int]:
        """
        Get the current position.
        
        Returns:
            Tuple of (x, y) coordinates
        """
        return (self.x, self.y)
    
    def consume_energy(self, amount: float) -> None:
        """
        Reduce energy by the specified amount.
        
        Args:
            amount: Energy to consume
        """
        self.energy = max(0, self.energy - amount)
        if self.energy <= 0:
            self.is_alive = False
    
    def gain_energy(self, amount: float) -> None:
        """
        Increase energy by the specified amount (capped at max_energy).
        
        Args:
            amount: Energy to gain
        """
        self.energy = min(self.max_energy, self.energy + amount)
    
    def take_damage(self, amount: float) -> None:
        """
        Reduce health by the specified amount.
        
        Args:
            amount: Damage to take
        """
        self.health = max(0, self.health - amount)
        if self.health <= 0:
            self.is_alive = False
    
    @abstractmethod
    def sense(self, world) -> list:
        """
        Generate sensory input for the entity's brain.
        
        Args:
            world: The World instance containing all entities
            
        Returns:
            List of sensory features (to be passed to the neural network)
        """
        pass
    
    @abstractmethod
    def step(self, world) -> None:
        """
        Execute one timestep of behavior (sense -> decide -> act).
        
        Args:
            world: The World instance containing all entities
        """
        pass
    
    def __repr__(self) -> str:
        """String representation of the entity."""
        return f"{self.__class__.__name__}(pos=({self.x}, {self.y}), energy={self.energy:.1f}, age={self.age})"
