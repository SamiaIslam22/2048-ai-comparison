import numpy as np
import random
from game.constants import *

class Board:
    """Core 2048 game logic"""
    
    def __init__(self):
        """Initialize empty board"""
        self.grid = np.zeros((BOARD_SIZE, BOARD_SIZE), dtype=int)
        self.score = 0
        self.add_random_tile()
        self.add_random_tile()
    
    def clone(self):
        """Create a deep copy of the board (useful for AI lookahead)"""
        new_board = Board.__new__(Board)
        new_board.grid = self.grid.copy()
        new_board.score = self.score
        return new_board
    
    def add_random_tile(self):
        """Add a random tile (2 or 4) to an empty cell"""
        empty_cells = list(zip(*np.where(self.grid == 0)))
        if empty_cells:
            row, col = random.choice(empty_cells)
            self.grid[row, col] = 2 if random.random() < TILE_2_PROB else 4
            return True
        return False
    
    def get_available_moves(self):
        """Return list of valid moves"""
        available = []
        for direction in DIRECTIONS:
            test_board = self.clone()
            if test_board.move(direction):
                available.append(direction)
        return available
    
    def is_game_over(self):
        """Check if no moves are possible"""
        return len(self.get_available_moves()) == 0
    
    def get_max_tile(self):
        """Return the highest tile value"""
        return np.max(self.grid)
    
    def move(self, direction):
        """
        Execute a move in the given direction
        Returns True if the move changed the board, False otherwise
        """
        original_grid = self.grid.copy()
        
        if direction == UP:
            self._move_up()
        elif direction == DOWN:
            self._move_down()
        elif direction == LEFT:
            self._move_left()
        elif direction == RIGHT:
            self._move_right()
        
        # Check if board changed
        moved = not np.array_equal(original_grid, self.grid)
        return moved
    
    def _move_left(self):
        """Slide and merge tiles to the left"""
        for row in range(BOARD_SIZE):
            self.grid[row] = self._merge_line(self.grid[row])
    
    def _move_right(self):
        """Slide and merge tiles to the right"""
        for row in range(BOARD_SIZE):
            self.grid[row] = self._merge_line(self.grid[row][::-1])[::-1]
    
    def _move_up(self):
        """Slide and merge tiles upward"""
        self.grid = self.grid.T  # Transpose
        self._move_left()
        self.grid = self.grid.T  # Transpose back
    
    def _move_down(self):
        """Slide and merge tiles downward"""
        self.grid = self.grid.T  # Transpose
        self._move_right()
        self.grid = self.grid.T  # Transpose back
    
    def _merge_line(self, line):
        """
        Merge a single line (row) to the left
        Example: [2, 2, 4, 0] -> [4, 4, 0, 0]
        """
        # Remove zeros
        non_zero = line[line != 0]
        
        # Merge adjacent equal tiles
        merged = []
        i = 0
        while i < len(non_zero):
            if i + 1 < len(non_zero) and non_zero[i] == non_zero[i + 1]:
                # Merge tiles
                merged_value = non_zero[i] * 2
                merged.append(merged_value)
                self.score += merged_value
                i += 2
            else:
                merged.append(non_zero[i])
                i += 1
        
        # Pad with zeros
        result = merged + [0] * (BOARD_SIZE - len(merged))
        return np.array(result)
    
    def __str__(self):
        """String representation for debugging"""
        return str(self.grid)
    
    def print_board(self):
        """Pretty print the board"""
        print("\nScore:", self.score)
        print("-" * (BOARD_SIZE * 6 + 1))
        for row in self.grid:
            print("|", end="")
            for cell in row:
                if cell == 0:
                    print("     |", end="")
                else:
                    print(f"{cell:5}|", end="")
            print()
            print("-" * (BOARD_SIZE * 6 + 1))