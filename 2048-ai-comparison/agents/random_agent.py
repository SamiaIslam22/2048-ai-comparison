import random
from agents.base_agent import BaseAgent

class RandomAgent(BaseAgent):
    """Agent that picks random valid moves"""
    
    def __init__(self):
        super().__init__(name="Random Agent")
    
    def get_move(self, board):
        """Pick a random valid move"""
        available_moves = board.get_available_moves()
        
        if available_moves:
            return random.choice(available_moves)
        
        return None  # No moves available