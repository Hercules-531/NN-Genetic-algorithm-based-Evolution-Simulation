"""
Predator Class - Agents that hunt prey for survival.
"""

from .entity import Entity
from .brain import Brain
from typing import List


class Predator(Entity):
    """Predator agent that hunts prey to gain energy using neural network brain."""
    
    def __init__(self, x: int, y: int, brain: Brain = None):
        super().__init__(x, y, initial_energy=100.0, initial_health=100.0)
        
        self.brain = brain if brain is not None else Brain()
        self.energy_cost_per_step = 1.5
        self.energy_gain_per_kill = 80.0
        self.kills = 0
        self.fitness = 0.0
    
    def sense(self, world) -> List[float]:
        return world.sensor_system.sense_predator(self, world)
    
    def step(self, world) -> None:
        if not self.is_alive:
            return
        
        sensory_input = self.sense(world)
        action = self.brain.decide_action(sensory_input)
        
        action_to_delta = {
            0: (0, -1),
            1: (0, 1),
            2: (-1, 0),
            3: (1, 0),
        }
        
        dx, dy = action_to_delta[action]
        self.move(dx, dy, world.grid_size)
        self.consume_energy(self.energy_cost_per_step)
    
    def catch_prey(self, prey) -> None:
        self.kills += 1
        self.gain_energy(self.energy_gain_per_kill)
    
    def __repr__(self) -> str:
        return f"Predator(pos=({self.x}, {self.y}), energy={self.energy:.1f}, kills={self.kills}, fitness={self.fitness:.1f})"
