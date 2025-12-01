"""
Brain Class - PyTorch neural network for agent decision-making.
"""

import torch
import torch.nn as nn
import copy
from typing import List


class Brain(nn.Module):
    """Neural network: 8 inputs -> 16 hidden -> 4 output actions."""
    
    def __init__(self, input_size: int = 8, hidden_size: int = 16, output_size: int = 4):
        super(Brain, self).__init__()
        
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.output_size = output_size
        
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.activation = nn.Tanh()
        self.fc2 = nn.Linear(hidden_size, output_size)
        
        self._initialize_weights()
    
    def _initialize_weights(self) -> None:
        nn.init.xavier_uniform_(self.fc1.weight, gain=0.5)
        nn.init.xavier_uniform_(self.fc2.weight, gain=0.5)
        nn.init.zeros_(self.fc1.bias)
        nn.init.zeros_(self.fc2.bias)
    
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.fc1(x)
        x = self.activation(x)
        x = self.fc2(x)
        return x
    
    def decide_action(self, sensory_input: List[float]) -> int:
        with torch.no_grad():
            input_tensor = torch.FloatTensor(sensory_input).unsqueeze(0)
            output = self.forward(input_tensor)
            action = torch.argmax(output, dim=1).item()
        return action
    
    def clone(self) -> 'Brain':
        new_brain = Brain(self.input_size, self.hidden_size, self.output_size)
        new_brain.load_state_dict(copy.deepcopy(self.state_dict()))
        return new_brain
    
    def mutate(self, mutation_rate: float = 0.1, mutation_strength: float = 0.2) -> None:
        with torch.no_grad():
            for param in self.parameters():
                mask = torch.rand_like(param) < mutation_rate
                noise = torch.randn_like(param) * mutation_strength
                param.add_(mask.float() * noise)
    
    @staticmethod
    def crossover(parent1: 'Brain', parent2: 'Brain') -> 'Brain':
        child = Brain(parent1.input_size, parent1.hidden_size, parent1.output_size)
        
        with torch.no_grad():
            child_state = child.state_dict()
            parent1_state = parent1.state_dict()
            parent2_state = parent2.state_dict()
            
            for key in child_state.keys():
                child_state[key] = (parent1_state[key] + parent2_state[key]) / 2.0
            
            child.load_state_dict(child_state)
        
        return child
    
    def save_weights(self, filepath: str) -> None:
        torch.save(self.state_dict(), filepath)
    
    def load_weights(self, filepath: str) -> None:
        self.load_state_dict(torch.load(filepath))
