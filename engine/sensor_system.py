"""
SensorSystem Class - Handles sensory perception for agents.
"""

import math
from typing import List, Tuple, TYPE_CHECKING

if TYPE_CHECKING:
    from biology.entity import Entity


class SensorSystem:
    """
    Provides sensory information to agents about their environment.
    
    This system calculates distances and directions to nearby entities,
    giving agents the information they need to make decisions.
    
    Attributes:
        vision_range (float): Maximum distance agents can sense
    """
    
    def __init__(self, vision_range: float = 7.0):
        """
        Initialize the sensor system.
        
        Args:
            vision_range: Maximum sensing distance (in grid cells)
        """
        self.vision_range = vision_range
    
    @staticmethod
    def calculate_distance(pos1: Tuple[int, int], pos2: Tuple[int, int]) -> float:
        """
        Calculate Euclidean distance between two positions.
        
        Args:
            pos1: First position (x, y)
            pos2: Second position (x, y)
            
        Returns:
            Distance as a float
        """
        dx = pos1[0] - pos2[0]
        dy = pos1[1] - pos2[1]
        return math.sqrt(dx * dx + dy * dy)
    
    @staticmethod
    def calculate_direction(from_pos: Tuple[int, int], to_pos: Tuple[int, int]) -> Tuple[float, float]:
        """
        Calculate direction vector from one position to another.
        
        Args:
            from_pos: Source position (x, y)
            to_pos: Target position (x, y)
            
        Returns:
            Normalized direction vector (dx, dy)
        """
        dx = to_pos[0] - from_pos[0]
        dy = to_pos[1] - from_pos[1]
        
        # Normalize
        distance = math.sqrt(dx * dx + dy * dy)
        if distance > 0:
            dx /= distance
            dy /= distance
        
        return (dx, dy)
    
    def find_nearest_entity(self, agent: 'Entity', entities: List['Entity']) -> Tuple[float, float, float]:
        """
        Find the nearest entity from a list.
        
        Args:
            agent: The agent doing the sensing
            entities: List of entities to search
            
        Returns:
            Tuple of (dx, dy, distance) to nearest entity
            Returns (0, 0, vision_range) if no entities found
        """
        if not entities:
            return (0.0, 0.0, self.vision_range)
        
        agent_pos = agent.get_position()
        min_distance = float('inf')
        nearest_pos = None
        
        for entity in entities:
            if entity == agent or not hasattr(entity, 'is_alive') or (hasattr(entity, 'is_alive') and not entity.is_alive):
                continue
            
            entity_pos = entity.get_position()
            distance = self.calculate_distance(agent_pos, entity_pos)
            
            if distance < min_distance and distance <= self.vision_range:
                min_distance = distance
                nearest_pos = entity_pos
        
        if nearest_pos is None:
            return (0.0, 0.0, self.vision_range)
        
        dx, dy = self.calculate_direction(agent_pos, nearest_pos)
        return (dx, dy, min_distance)
    
    def sense_predator(self, predator: 'Entity', world) -> List[float]:
        """
        Generate sensory input for a predator.
        
        Args:
            predator: The predator agent
            world: The World instance
            
        Returns:
            List of 8 features:
            [nearest_prey_dx, nearest_prey_dy, nearest_prey_dist,
             nearest_predator_dx, nearest_predator_dy, nearest_predator_dist,
             nearest_food_dx, nearest_food_dy]
        """
        # Find nearest prey
        prey_dx, prey_dy, prey_dist = self.find_nearest_entity(predator, world.prey_list)
        
        # Find nearest other predator (for avoiding crowding)
        pred_dx, pred_dy, pred_dist = self.find_nearest_entity(predator, world.predator_list)
        
        # Food (not relevant for predators, but included for consistent input size)
        food_list = [f for f in world.food_list if not f.is_consumed]
        food_dx, food_dy, food_dist = self.find_nearest_entity(predator, food_list) if food_list else (0.0, 0.0, self.vision_range)
        
        # Normalize distances (0 to 1 range)
        norm_prey_dist = min(prey_dist / self.vision_range, 1.0)
        norm_pred_dist = min(pred_dist / self.vision_range, 1.0)
        
        return [
            prey_dx,
            prey_dy,
            norm_prey_dist,
            pred_dx,
            pred_dy,
            norm_pred_dist,
            food_dx,
            food_dy
        ]
    
    def sense_prey(self, prey: 'Entity', world) -> List[float]:
        """
        Generate sensory input for prey.
        
        Args:
            prey: The prey agent
            world: The World instance
            
        Returns:
            List of 8 features:
            [nearest_prey_dx, nearest_prey_dy, nearest_prey_dist,
             nearest_predator_dx, nearest_predator_dy, nearest_predator_dist,
             nearest_food_dx, nearest_food_dy]
        """
        # Find nearest other prey (for herding behavior)
        prey_dx, prey_dy, prey_dist = self.find_nearest_entity(prey, world.prey_list)
        
        # Find nearest predator (CRITICAL for survival)
        pred_dx, pred_dy, pred_dist = self.find_nearest_entity(prey, world.predator_list)
        
        # Find nearest food
        food_list = [f for f in world.food_list if not f.is_consumed]
        food_dx, food_dy, food_dist = self.find_nearest_entity(prey, food_list) if food_list else (0.0, 0.0, self.vision_range)
        
        # Normalize distances
        norm_prey_dist = min(prey_dist / self.vision_range, 1.0)
        norm_pred_dist = min(pred_dist / self.vision_range, 1.0)
        
        return [
            prey_dx,
            prey_dy,
            norm_prey_dist,
            pred_dx,
            pred_dy,
            norm_pred_dist,
            food_dx,
            food_dy
        ]
