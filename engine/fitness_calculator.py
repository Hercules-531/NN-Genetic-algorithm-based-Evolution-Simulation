"""
FitnessCalculator Class - Calculates fitness scores for genetic algorithm.
"""

import math
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from biology.predator import Predator
    from biology.prey import Prey


class FitnessCalculator:
    """
    Calculates fitness scores for agents based on their performance.
    
    Uses distance-based rewards to ensure fitness variance even when
    agents don't achieve their primary goals (catching prey/eating food).
    This is critical for early generations when random neural networks
    produce mostly failures.
    """
    
    def __init__(self):
        """Initialize the fitness calculator."""
        pass
    
    def calculate_predator_fitness(self, predator: 'Predator', world) -> float:
        """
        Calculate fitness for a predator.
        
        Fitness components:
        1. Primary reward: 100 points per kill
        2. Proximity bonus: (10 - distance_to_nearest_prey) when close
        3. Survival bonus: Small reward for staying alive
        
        Args:
            predator: The predator to evaluate
            world: The World instance
            
        Returns:
            Fitness score (higher is better)
        """
        fitness = 0.0
        
        # Primary reward: kills
        fitness += predator.kills * 100.0
        
        # Proximity bonus (encourages moving toward prey even without catching)
        if world.prey_list:
            alive_prey = [p for p in world.prey_list if p.is_alive]
            if alive_prey:
                predator_pos = predator.get_position()
                min_distance = float('inf')
                
                for prey in alive_prey:
                    prey_pos = prey.get_position()
                    dx = predator_pos[0] - prey_pos[0]
                    dy = predator_pos[1] - prey_pos[1]
                    distance = math.sqrt(dx * dx + dy * dy)
                    min_distance = min(min_distance, distance)
                
                # Reward being close (max 10 points when distance = 0)
                proximity_bonus = max(0, 10 - min_distance)
                fitness += proximity_bonus
        
        # Survival bonus (age contributes slightly)
        fitness += predator.age * 0.1
        
        return max(0, fitness)
    
    def calculate_prey_fitness(self, prey: 'Prey', world) -> float:
        """
        Calculate fitness for prey.
        
        Fitness components:
        1. Primary reward: 50 points per food eaten
        2. Food approach bonus: (10 - distance_to_food) when close
        3. Predator avoidance bonus: distance_to_predator (staying far from danger)
        4. Survival bonus: Staying alive is good
        
        Args:
            prey: The prey to evaluate
            world: The World instance
            
        Returns:
            Fitness score (higher is better)
        """
        fitness = 0.0
        
        # Primary reward: food eaten
        fitness += prey.food_eaten * 50.0
        
        # Food approach bonus
        available_food = [f for f in world.food_list if not f.is_consumed]
        if available_food:
            prey_pos = prey.get_position()
            min_food_distance = float('inf')
            
            for food in available_food:
                food_pos = food.get_position()
                dx = prey_pos[0] - food_pos[0]
                dy = prey_pos[1] - food_pos[1]
                distance = math.sqrt(dx * dx + dy * dy)
                min_food_distance = min(min_food_distance, distance)
            
            # Reward being close to food
            food_bonus = max(0, 10 - min_food_distance)
            fitness += food_bonus
        
        # Predator avoidance bonus
        if world.predator_list:
            alive_predators = [p for p in world.predator_list if p.is_alive]
            if alive_predators:
                prey_pos = prey.get_position()
                min_predator_distance = float('inf')
                
                for predator in alive_predators:
                    pred_pos = predator.get_position()
                    dx = prey_pos[0] - pred_pos[0]
                    dy = prey_pos[1] - pred_pos[1]
                    distance = math.sqrt(dx * dx + dy * dy)
                    min_predator_distance = min(min_predator_distance, distance)
                
                # Reward staying far from predators (max 10 points when distance >= 10)
                avoidance_bonus = min(10, min_predator_distance)
                fitness += avoidance_bonus
        
        # Survival bonus
        fitness += prey.age * 0.1
        
        return max(0, fitness)
