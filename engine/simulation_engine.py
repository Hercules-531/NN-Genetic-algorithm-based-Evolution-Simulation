"""
SimulationEngine Class - Main orchestrator for the neuroevolution simulation.
"""

from typing import List, Dict
from biology.predator import Predator
from biology.prey import Prey
from .world import World
from .fitness_calculator import FitnessCalculator
from .genetic_algorithm import GeneticAlgorithm


class SimulationEngine:
    """Orchestrates simulation lifecycle: initialization, generation execution, fitness evaluation, evolution."""
    
    def __init__(
        self,
        grid_size: int = 25,
        initial_predator_count: int = 8,
        initial_prey_count: int = 20,
        initial_food_count: int = 15,
        steps_per_generation: int = 75,
        vision_range: float = 7.0,
        mutation_rate: float = 0.1
    ):
        self.world = World(grid_size, vision_range)
        self.fitness_calculator = FitnessCalculator()
        self.genetic_algorithm = GeneticAlgorithm(mutation_rate=mutation_rate)
        
        self.generation = 0
        self.steps_per_generation = steps_per_generation
        self.initial_predator_count = initial_predator_count
        self.initial_prey_count = initial_prey_count
        self.initial_food_count = initial_food_count
        
        self.history: List[Dict] = []
        self._initialize_population()
    
    def _initialize_population(self) -> None:
        predators = [Predator(0, 0) for _ in range(self.initial_predator_count)]
        prey = [Prey(0, 0) for _ in range(self.initial_prey_count)]
        
        self.world.spawn_agents_clustered(predators, prey)
        self.world.spawn_food_clusters(self.initial_food_count)
    
    def run_generation(self) -> Dict:
        for step in range(self.steps_per_generation):
            for predator in self.world.predator_list:
                if predator.is_alive:
                    predator.step(self.world)
            
            for prey in self.world.prey_list:
                if prey.is_alive:
                    prey.step(self.world)
            
            self.world.detect_collisions()
        
        self._calculate_fitness()
        stats = self._collect_stats()
        self.history.append(stats)
        self._evolve_next_generation()
        
        self.generation += 1
        return stats
    
    def _calculate_fitness(self) -> None:
        for predator in self.world.predator_list:
            predator.fitness = self.fitness_calculator.calculate_predator_fitness(predator, self.world)
        
        for prey in self.world.prey_list:
            prey.fitness = self.fitness_calculator.calculate_prey_fitness(prey, self.world)
    
    def _evolve_next_generation(self) -> None:
        new_predators = self.genetic_algorithm.evolve_population(
            self.world.predator_list,
            self.initial_predator_count,
            Predator
        )
        
        new_prey = self.genetic_algorithm.evolve_population(
            self.world.prey_list,
            self.initial_prey_count,
            Prey
        )
        
        self.world.spawn_agents_clustered(new_predators, new_prey)
        self.world.spawn_food_clusters(self.initial_food_count)
        self.genetic_algorithm.adaptive_mutation(self.generation)
    
    def _collect_stats(self) -> Dict:
        alive_predators = self.world.get_alive_predators()
        alive_prey = self.world.get_alive_prey()
        world_stats = self.world.get_stats()
        
        return {
            'generation': self.generation,
            'predator_count': len(alive_predators),
            'prey_count': len(alive_prey),
            'food_remaining': world_stats['food_count'],
            'avg_predator_energy': world_stats['avg_predator_energy'],
            'avg_prey_energy': world_stats['avg_prey_energy'],
            'avg_predator_health': sum(p.health for p in alive_predators) / len(alive_predators) if alive_predators else 0,
            'avg_prey_health': sum(p.health for p in alive_prey) / len(alive_prey) if alive_prey else 0,
            'avg_predator_fitness': sum(p.fitness for p in self.world.predator_list) / len(self.world.predator_list) if self.world.predator_list else 0,
            'avg_prey_fitness': sum(p.fitness for p in self.world.prey_list) / len(self.world.prey_list) if self.world.prey_list else 0,
            'total_kills': world_stats['total_predator_kills'],
            'total_food_eaten': world_stats['total_prey_food_eaten'],
            'best_predator_fitness': max((p.fitness for p in self.world.predator_list), default=0),
            'best_prey_fitness': max((p.fitness for p in self.world.prey_list), default=0),
        }
    
    def get_current_state(self) -> Dict:
        return {
            'generation': self.generation,
            'predators': [(p.x, p.y, p.is_alive) for p in self.world.predator_list],
            'prey': [(p.x, p.y, p.is_alive) for p in self.world.prey_list],
            'food': [(f.x, f.y, not f.is_consumed) for f in self.world.food_list],
            'grid_size': self.world.grid_size,
        }
    
    def reset(self) -> None:
        self.generation = 0
        self.history.clear()
        self._initialize_population()
