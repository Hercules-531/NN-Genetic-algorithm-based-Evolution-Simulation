"""
Biology Module - Core agent and entity classes for the neuroevolution ecosystem.
"""

from .entity import Entity
from .brain import Brain
from .predator import Predator
from .prey import Prey
from .food import Food

__all__ = ['Entity', 'Brain', 'Predator', 'Prey', 'Food']
