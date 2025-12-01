"""
DataPersistence Class - Handles saving/loading simulation data.
"""

import json
import os
from typing import List, Dict


class DataPersistence:
    """
    Manages file-based data persistence for the simulation.
    
    Uses:
    - JSON for statistics and history
    - PyTorch .pth files for neural network weights
    
    Attributes:
        save_dir (str): Directory for saved files
    """
    
    def __init__(self, save_dir: str = "./saved_data"):
        """
        Initialize the data persistence manager.
        
        Args:
            save_dir: Directory to save files
        """
        self.save_dir = save_dir
        
        # Create directory if it doesn't exist
        os.makedirs(save_dir, exist_ok=True)
    
    def save_statistics(self, history: List[Dict], filename: str = "simulation_stats.json") -> None:
        """
        Save simulation history to JSON file.
        
        Args:
            history: List of generation statistics
            filename: Output filename
        """
        filepath = os.path.join(self.save_dir, filename)
        
        with open(filepath, 'w') as f:
            json.dump(history, f, indent=2)
        
        print(f"✓ Statistics saved to {filepath}")
    
    def load_statistics(self, filename: str = "simulation_stats.json") -> List[Dict]:
        """
        Load simulation history from JSON file.
        
        Args:
            filename: Input filename
            
        Returns:
            List of generation statistics
        """
        filepath = os.path.join(self.save_dir, filename)
        
        if not os.path.exists(filepath):
            print(f"⚠ File not found: {filepath}")
            return []
        
        with open(filepath, 'r') as f:
            history = json.load(f)
        
        print(f"✓ Statistics loaded from {filepath}")
        return history
    
    def save_best_brain(self, brain, agent_type: str, generation: int) -> None:
        """
        Save the best brain weights to a .pth file.
        
        Args:
            brain: Brain object to save
            agent_type: "predator" or "prey"
            generation: Current generation number
        """
        filename = f"best_{agent_type}_gen{generation}.pth"
        filepath = os.path.join(self.save_dir, filename)
        
        brain.save_weights(filepath)
        print(f"✓ Best {agent_type} brain saved to {filepath}")
    
    def load_brain(self, brain, filename: str) -> None:
        """
        Load brain weights from a .pth file.
        
        Args:
            brain: Brain object to load into
            filename: Input filename
        """
        filepath = os.path.join(self.save_dir, filename)
        
        if not os.path.exists(filepath):
            print(f"⚠ File not found: {filepath}")
            return
        
        brain.load_weights(filepath)
        print(f"✓ Brain loaded from {filepath}")
    
    def save_config(self, config: Dict, filename: str = "config.json") -> None:
        """
        Save configuration parameters to JSON.
        
        Args:
            config: Configuration dictionary
            filename: Output filename
        """
        filepath = os.path.join(self.save_dir, filename)
        
        with open(filepath, 'w') as f:
            json.dump(config, f, indent=2)
        
        print(f"✓ Configuration saved to {filepath}")
    
    def load_config(self, filename: str = "config.json") -> Dict:
        """
        Load configuration parameters from JSON.
        
        Args:
            filename: Input filename
            
        Returns:
            Configuration dictionary
        """
        filepath = os.path.join(self.save_dir, filename)
        
        if not os.path.exists(filepath):
            print(f"⚠ File not found: {filepath}")
            return {}
        
        with open(filepath, 'r') as f:
            config = json.load(f)
        
        print(f"✓ Configuration loaded from {filepath}")
        return config
    
    def auto_save(self, engine, save_interval: int = 10) -> None:
        """
        Automatically save data at regular intervals.
        
        Args:
            engine: SimulationEngine instance
            save_interval: Save every N generations
        """
        if engine.generation % save_interval == 0 and engine.generation > 0:
            self.save_statistics(engine.history)
            
            # Save best brains
            if engine.world.predator_list:
                best_predator = max(engine.world.predator_list, key=lambda p: p.fitness)
                self.save_best_brain(best_predator.brain, "predator", engine.generation)
            
            if engine.world.prey_list:
                best_prey = max(engine.world.prey_list, key=lambda p: p.fitness)
                self.save_best_brain(best_prey.brain, "prey", engine.generation)
