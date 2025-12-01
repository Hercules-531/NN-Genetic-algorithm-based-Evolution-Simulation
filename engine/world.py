"""
World Class - Manages the simulation grid and entities.
"""

import random
from typing import List
from biology.predator import Predator
from biology.prey import Prey
from biology.food import Food
from .sensor_system import SensorSystem


class World:
    """Manages the 2D grid world and all entities."""
    
    def __init__(self, grid_size: int = 25, vision_range: float = 7.0):
        self.grid_size = grid_size
        self.predator_list: List[Predator] = []
        self.prey_list: List[Prey] = []
        self.food_list: List[Food] = []
        self.sensor_system = SensorSystem(vision_range)
    
    def spawn_food_clusters(self, num_food: int = 15, num_clusters: int = 3) -> None:
        self.food_list.clear()
        
        if num_food == 0 or num_clusters == 0:
            return
        
        cluster_centers = []
        margin = min(5, self.grid_size // 4)
        for _ in range(num_clusters):
            cx = random.randint(margin, max(margin, self.grid_size - margin - 1))
            cy = random.randint(margin, max(margin, self.grid_size - margin - 1))
            cluster_centers.append((cx, cy))
        
        food_per_cluster = num_food // num_clusters
        for center_x, center_y in cluster_centers:
            for _ in range(food_per_cluster):
                offset_x = random.randint(-3, 3)
                offset_y = random.randint(-3, 3)
                x = max(0, min(self.grid_size - 1, center_x + offset_x))
                y = max(0, min(self.grid_size - 1, center_y + offset_y))
                
                food = Food(x, y)
                self.food_list.append(food)
        
        remaining = num_food - len(self.food_list)
        for _ in range(remaining):
            x = random.randint(0, self.grid_size - 1)
            y = random.randint(0, self.grid_size - 1)
            self.food_list.append(Food(x, y))
    
    def spawn_agents_clustered(self, predators: List[Predator], prey: List[Prey]) -> None:
        center_start = self.grid_size // 4
        center_end = 3 * self.grid_size // 4
        
        for predator in predators:
            predator.x = random.randint(center_start, center_end)
            predator.y = random.randint(center_start, center_end)
        
        for p in prey:
            p.x = random.randint(center_start, center_end)
            p.y = random.randint(center_start, center_end)
        
        self.predator_list = predators
        self.prey_list = prey
    
    def detect_collisions(self) -> None:
        """Detect and handle collisions between entities."""
        for predator in self.predator_list:
            if not predator.is_alive:
                continue
            
            pred_pos = predator.get_position()
            
            for prey in self.prey_list:
                if not prey.is_alive:
                    continue
                
                prey_pos = prey.get_position()
                
                if pred_pos == prey_pos:
                    predator.catch_prey(prey)
                    prey.die_from_predator()
        
        for prey in self.prey_list:
            if not prey.is_alive:
                continue
            
            prey_pos = prey.get_position()
            
            for food in self.food_list:
                if food.is_consumed:
                    continue
                
                food_pos = food.get_position()
                
                if prey_pos == food_pos:
                    energy_gained = food.consume()
                    prey.eat_food(food)
    
    def get_alive_predators(self) -> List[Predator]:
        return [p for p in self.predator_list if p.is_alive]
    
    def get_alive_prey(self) -> List[Prey]:
        return [p for p in self.prey_list if p.is_alive]
    
    def get_available_food(self) -> List[Food]:
        return [f for f in self.food_list if not f.is_consumed]
    
    def get_stats(self) -> dict:
        alive_predators = self.get_alive_predators()
        alive_prey = self.get_alive_prey()
        
        return {
            'predator_count': len(alive_predators),
            'prey_count': len(alive_prey),
            'food_count': len(self.get_available_food()),
            'avg_predator_energy': sum(p.energy for p in alive_predators) / len(alive_predators) if alive_predators else 0,
            'avg_prey_energy': sum(p.energy for p in alive_prey) / len(alive_prey) if alive_prey else 0,
            'total_predator_kills': sum(p.kills for p in self.predator_list),
            'total_prey_food_eaten': sum(p.food_eaten for p in self.prey_list),
        }
