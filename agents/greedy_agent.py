from agents.base_agent import BaseAgent

class GreedyAgent(BaseAgent):
    """Agent that picks the move with highest immediate score gain"""
    
    def __init__(self):
        super().__init__(name="Greedy Agent")
    
    def get_move(self, board):
        """Pick move that gives highest immediate score"""
        available_moves = board.get_available_moves()
        
        if not available_moves:
            return None
        
        best_move = None
        best_score = -1
        
        for move in available_moves:
            # Simulate the move
            test_board = board.clone()
            test_board.move(move)
            
            score_gain = test_board.score - board.score
            
            if score_gain > best_score:
                best_score = score_gain
                best_move = move
        
        # If no move gives score, just pick first available
        return best_move if best_move else available_moves[0]