from agents.base_agent import BaseAgent
from heuristics.evaluators import evaluate_board
from game.constants import *
import math

class ExpectimaxAgent(BaseAgent):
    """
    Improved Expectimax with move ordering and optimizations
    """
    
    def __init__(self, max_depth=4):
        super().__init__(name="Expectimax Agent")
        self.max_depth = max_depth
        self.nodes_searched = 0
    
    def get_move(self, board):
        """Find best move using expectimax with move ordering"""
        available_moves = board.get_available_moves()
        
        if not available_moves:
            return None
        
        self.nodes_searched = 0
        
        # Evaluate each move
        move_scores = []
        for move in available_moves:
            test_board = board.clone()
            test_board.move(move)
            
            # Quick heuristic for move ordering
            score = self.expectimax(test_board, self.max_depth, False)
            move_scores.append((move, score))
        
        # Return move with highest score
        best_move = max(move_scores, key=lambda x: x[1])[0]
        
        return best_move
    
    def expectimax(self, board, depth, is_max):
        """
        Expectimax algorithm
        is_max=True: player's turn (maximize)
        is_max=False: random tile placement (expectation)
        """
        self.nodes_searched += 1
        
        # Terminal conditions
        if depth == 0 or board.is_game_over():
            return evaluate_board(board)
        
        if is_max:
            # Player's turn - maximize
            max_score = -math.inf
            available_moves = board.get_available_moves()
            
            if not available_moves:
                return evaluate_board(board)
            
            # Try moves in a smart order (prefer down and right)
            move_order = self._order_moves(available_moves)
            
            for move in move_order:
                test_board = board.clone()
                if test_board.move(move):
                    score = self.expectimax(test_board, depth - 1, False)
                    max_score = max(max_score, score)
            
            return max_score if max_score != -math.inf else 0
        
        else:
            # Random tile placement - expected value
            empty_cells = [(r, c) for r in range(4) for c in range(4) if board.grid[r][c] == 0]
            
            if not empty_cells:
                return evaluate_board(board)
            
            # Sample a subset of empty cells for speed (optimization)
            # For depth > 2, we can sample fewer positions
            if depth <= 2 and len(empty_cells) > 6:
                # Sample random positions weighted by proximity to max tile
                import random
                sample_size = min(6, len(empty_cells))
                empty_cells = random.sample(empty_cells, sample_size)
            
            expected = 0
            
            for row, col in empty_cells:
                # Try placing a 2 (90% chance)
                board2 = board.clone()
                board2.grid[row][col] = 2
                score_2 = self.expectimax(board2, depth - 1, True)
                
                # Try placing a 4 (10% chance)
                board4 = board.clone()
                board4.grid[row][col] = 4
                score_4 = self.expectimax(board4, depth - 1, True)
                
                expected += (score_2 * 0.9 + score_4 * 0.1) / len(empty_cells)
            
            return expected
    
    def _order_moves(self, moves):
        """
        Order moves to try better ones first (helps with pruning later)
        Prefer down and left to build snake pattern
        """
        priority = {DOWN: 0, LEFT: 1, RIGHT: 2, UP: 3}
        return sorted(moves, key=lambda m: priority.get(m, 4))