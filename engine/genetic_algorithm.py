"""
GeneticAlgorithm Class - Evolves agent populations using neuroevolution.
"""

import random
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from biology.predator import Predator
    from biology.prey import Prey


class GeneticAlgorithm:
    """Genetic algorithm for evolving neural network brains."""
    
    def __init__(
        self,
        selection_rate: float = 0.3,
        mutation_rate: float = 0.1,
        mutation_strength: float = 0.2,
        elitism_rate: float = 0.1
    ):
        self.selection_rate = selection_rate
        self.mutation_rate = mutation_rate
        self.mutation_strength = mutation_strength
        self.elitism_rate = elitism_rate
    
    def evolve_population(
        self,
        agents: List,
        target_population: int,
        agent_class
    ) -> List:
        if not agents or len(agents) == 0:
            return [agent_class(0, 0) for _ in range(target_population)]
        
        sorted_agents = sorted(agents, key=lambda a: a.fitness, reverse=True)
        
        num_elite = max(1, int(target_population * self.elitism_rate))
        new_population = []
        
        for i in range(min(num_elite, len(sorted_agents))):
            elite_agent = sorted_agents[i]
            new_brain = elite_agent.brain.clone()
            new_agent = agent_class(0, 0, brain=new_brain)
            new_population.append(new_agent)
        
        num_parents = max(2, int(len(sorted_agents) * self.selection_rate))
        parents = sorted_agents[:num_parents]
        
        if len(parents) < 2:
            parents = sorted_agents[:min(2, len(sorted_agents))]
        
        if len(parents) == 0:
            return [agent_class(0, 0) for _ in range(target_population)]
        
        while len(new_population) < target_population:
            if len(parents) == 1:
                parent1 = parent2 = parents[0]
            else:
                parent1 = random.choice(parents)
                parent2 = random.choice(parents)
            
            from biology.brain import Brain
            child_brain = Brain.crossover(parent1.brain, parent2.brain)
            child_brain.mutate(self.mutation_rate, self.mutation_strength)
            
            child_agent = agent_class(0, 0, brain=child_brain)
            new_population.append(child_agent)
        
        return new_population[:target_population]
    
    def adaptive_mutation(self, generation: int, max_generations: int = 1000) -> None:
        progress = min(1.0, generation / max_generations)
        self.mutation_strength = 0.2 * (1.0 - 0.7 * progress)
