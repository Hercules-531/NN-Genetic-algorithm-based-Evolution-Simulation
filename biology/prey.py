"""
Prey Class - Agents that eat food and avoid predators.
"""

from .entity import Entity
from .brain import Brain
from typing import List


class Prey(Entity):
    """Prey agent that seeks food and avoids predators using neural network brain."""
    
    def __init__(self, x: int, y: int, brain: Brain = None):
        super().__init__(x, y, initial_energy=100.0, initial_health=100.0)
        
        self.brain = brain if brain is not None else Brain()
        self.energy_cost_per_step = 1.0
        self.energy_gain_per_food = 50.0
        self.food_eaten = 0
        self.fitness = 0.0
    
    def sense(self, world) -> List[float]:
        return world.sensor_system.sense_prey(self, world)
    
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
    
    def eat_food(self, food) -> None:
        self.food_eaten += 1
        self.gain_energy(self.energy_gain_per_food)
    
    def die_from_predator(self) -> None:
        self.is_alive = False
        self.health = 0
    
    def __repr__(self) -> str:
        return f"Prey(pos=({self.x}, {self.y}), energy={self.energy:.1f}, food_eaten={self.food_eaten}, fitness={self.fitness:.1f})"
