"""
ConfigManager Class - Manages simulation configuration parameters.
"""

from typing import Dict, Any


class ConfigManager:
    """
    Centralized configuration management for the simulation.
    
    Stores and validates all tunable parameters.
    
    Attributes:
        config (Dict): Configuration parameters
    """
    
    DEFAULT_CONFIG = {
        # World parameters
        'grid_size': 25,
        'vision_range': 7.0,
        
        # Population parameters
        'initial_predator_count': 8,
        'initial_prey_count': 20,
        'initial_food_count': 15,
        
        # Simulation parameters
        'steps_per_generation': 75,
        
        # Genetic algorithm parameters
        'mutation_rate': 0.1,
        'mutation_strength': 0.2,
        'selection_rate': 0.3,
        'elitism_rate': 0.1,
        
        # Visualization parameters
        'fig_size': (8, 8),
        'auto_save_interval': 10,
    }
    
    PARAMETER_RANGES = {
        'grid_size': (15, 50),
        'vision_range': (3.0, 10.0),
        'initial_predator_count': (5, 20),
        'initial_prey_count': (10, 50),
        'initial_food_count': (10, 50),
        'steps_per_generation': (50, 200),
        'mutation_rate': (0.01, 0.5),
    }
    
    def __init__(self, custom_config: Dict = None):
        """
        Initialize the configuration manager.
        
        Args:
            custom_config: Optional custom configuration to override defaults
        """
        self.config = self.DEFAULT_CONFIG.copy()
        
        if custom_config:
            self.update_config(custom_config)
    
    def update_config(self, updates: Dict[str, Any]) -> None:
        """
        Update configuration parameters with validation.
        
        Args:
            updates: Dictionary of parameters to update
        """
        for key, value in updates.items():
            if key in self.config:
                # Validate range if applicable
                if key in self.PARAMETER_RANGES:
                    min_val, max_val = self.PARAMETER_RANGES[key]
                    if not (min_val <= value <= max_val):
                        print(f"⚠ Warning: {key}={value} out of range [{min_val}, {max_val}]. Clamping.")
                        value = max(min_val, min(max_val, value))
                
                self.config[key] = value
            else:
                print(f"⚠ Warning: Unknown parameter '{key}' ignored.")
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get a configuration value.
        
        Args:
            key: Parameter name
            default: Default value if key not found
            
        Returns:
            Configuration value
        """
        return self.config.get(key, default)
    
    def get_all(self) -> Dict:
        """
        Get all configuration parameters.
        
        Returns:
            Complete configuration dictionary
        """
        return self.config.copy()
    
    def reset_to_defaults(self) -> None:
        """Reset all parameters to default values."""
        self.config = self.DEFAULT_CONFIG.copy()
    
    def get_quick_start_config(self) -> Dict:
        """
        Get optimized configuration for guaranteed early interactions.
        
        Returns:
            Optimized configuration dictionary
        """
        return {
            'grid_size': 20,
            'vision_range': 8.0,
            'initial_predator_count': 10,
            'initial_prey_count': 25,
            'initial_food_count': 20,
            'steps_per_generation': 60,
            'mutation_rate': 0.15,
        }
    
    def __repr__(self) -> str:
        """String representation of configuration."""
        params = []
        for key, value in self.config.items():
            params.append(f"{key}={value}")
        return f"ConfigManager({', '.join(params)})"
