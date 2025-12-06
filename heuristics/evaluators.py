import numpy as np

def evaluate_board(board):
    """
    Improved evaluation function with balanced heuristics
    Tuned weights based on successful 2048 AI implementations
    """
    grid = board.grid
    
    score = 0
    
    # 1. Empty cells (critical for having moves available)
    # Reduced from 10000 to 2700 - was dominating too much
    empty_cells = np.sum(grid == 0)
    score += empty_cells ** 2 * 2700
    
    # 2. Monotonicity (snake pattern) - most important heuristic
    score += monotonicity_score(grid) * 1000
    
    # 3. Smoothness - adjacent tiles should be similar
    # Increased from 100 to 200
    score += smoothness_score(grid) * 200
    
    # 4. Max tile value - reward progress
    # Reduced from 100 to 10 - let other heuristics dominate
    score += np.max(grid) * 10
    
    # 5. Corner bonus (prefer max in corner, but not a harsh penalty)
    # Changed from -50000 penalty to positive bonus
    if max_in_corner(grid):
        score += np.max(grid) * 25
    
    # 6. Merge potential - reward having adjacent equal tiles
    score += merge_potential(grid) * 500
    
    # 7. Board position score - prefer specific positions
    score += position_score(grid)
    
    return score

def max_in_corner(grid):
    """Check if max tile is in a corner"""
    max_val = np.max(grid)
    corners = [grid[0,0], grid[0,3], grid[3,0], grid[3,3]]
    return max_val in corners

def merge_potential(grid):
    """
    Count pairs of adjacent equal tiles
    More merge opportunities = better position
    """
    merges = 0
    
    for i in range(4):
        for j in range(4):
            if grid[i][j] == 0:
                continue
            # Check right
            if j < 3 and grid[i][j] == grid[i][j+1]:
                merges += grid[i][j]
            # Check down
            if i < 3 and grid[i][j] == grid[i+1][j]:
                merges += grid[i][j]
    
    return merges

def position_score(grid):
    """
    Reward tiles being in specific positions
    Prefer snake pattern: higher values in corners/edges
    """
    # Weight matrix - prefer bottom-left corner
    weights = np.array([
        [6, 5, 4, 3],
        [5, 4, 3, 2],
        [4, 3, 2, 1],
        [3, 2, 1, 0]
    ])
    
    # Try all 4 rotations and pick the best
    scores = []
    for _ in range(4):
        grid = np.rot90(grid)
        score = np.sum(grid * weights)
        scores.append(score)
    
    return max(scores)

def monotonicity_score(grid):
    """
    Simplified monotonicity calculation
    Reward rows/columns that decrease in one direction
    """
    totals = [0, 0, 0, 0]  # left, right, up, down
    
    # Check horizontal monotonicity
    for row in range(4):
        current = 0
        next_pos = 1
        while next_pos < 4:
            while next_pos < 4 and grid[row][next_pos] == 0:
                next_pos += 1
            if next_pos >= 4:
                break
                
            current_val = np.log2(grid[row][current]) if grid[row][current] > 0 else 0
            next_val = np.log2(grid[row][next_pos]) if grid[row][next_pos] > 0 else 0
            
            if current_val > next_val:
                totals[0] += next_val - current_val
            elif current_val < next_val:
                totals[1] += current_val - next_val
                
            current = next_pos
            next_pos += 1
    
    # Check vertical monotonicity
    for col in range(4):
        current = 0
        next_pos = 1
        while next_pos < 4:
            while next_pos < 4 and grid[next_pos][col] == 0:
                next_pos += 1
            if next_pos >= 4:
                break
                
            current_val = np.log2(grid[current][col]) if grid[current][col] > 0 else 0
            next_val = np.log2(grid[next_pos][col]) if grid[next_pos][col] > 0 else 0
            
            if current_val > next_val:
                totals[2] += next_val - current_val
            elif current_val < next_val:
                totals[3] += current_val - next_val
                
            current = next_pos
            next_pos += 1
    
    return max(totals[0], totals[1]) + max(totals[2], totals[3])

def smoothness_score(grid):
    """Reward similar adjacent values (easier to merge)"""
    smoothness = 0
    
    for x in range(4):
        for y in range(4):
            if grid[x][y] != 0:
                value = np.log2(grid[x][y])
                
                # Check right neighbor
                if y < 3 and grid[x][y+1] != 0:
                    target_value = np.log2(grid[x][y+1])
                    smoothness -= abs(value - target_value)
                
                # Check down neighbor  
                if x < 3 and grid[x+1][y] != 0:
                    target_value = np.log2(grid[x+1][y])
                    smoothness -= abs(value - target_value)
    
    return smoothness