from abc import ABC, abstractmethod

class BaseAgent(ABC):
    """Abstract base class for all 2048 AI agents"""
    
    def __init__(self, name="BaseAgent"):
        self.name = name
    
    @abstractmethod
    def get_move(self, board):
        """
        Given a board state, return the best move
        
        Args:
            board: Board object
            
        Returns:
            str: One of 'up', 'down', 'left', 'right'
        """
        pass
    
    def __str__(self):
        return self.name