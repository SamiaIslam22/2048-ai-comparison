from game.board import Board
from game.constants import *
from agents.random_agent import RandomAgent
from agents.greedy_agent import GreedyAgent

def play_game(agent, verbose=False):
    """Play a single game with given agent"""
    board = Board()
    moves = 0
    
    if verbose:
        print(f"\n{'='*50}")
        print(f"Playing with {agent.name}")
        print(f"{'='*50}")
        board.print_board()
    
    while not board.is_game_over():
        move = agent.get_move(board)
        
        if move and board.move(move):
            board.add_random_tile()
            moves += 1
            
            if verbose and moves % 10 == 0:
                print(f"\nMove {moves}:")
                board.print_board()
    
    if verbose:
        print("\n=== GAME OVER ===")
        board.print_board()
        print(f"Max Tile: {board.get_max_tile()}")
        print(f"Total Moves: {moves}")
    
    return {
        'score': board.score,
        'max_tile': board.get_max_tile(),
        'moves': moves
    }

def compare_agents():
    """Run multiple games and compare agents"""
    agents = [
        RandomAgent(),
        GreedyAgent()
    ]
    
    num_games = 5  # Run 5 games per agent
    
    print("\n" + "="*60)
    print("COMPARING AGENTS")
    print("="*60)
    
    for agent in agents:
        print(f"\nTesting {agent.name}...")
        
        results = []
        for i in range(num_games):
            print(f"  Game {i+1}/{num_games}...", end=" ")
            result = play_game(agent, verbose=False)
            results.append(result)
            print(f"Score: {result['score']}, Max Tile: {result['max_tile']}")
        
        # Calculate averages
        avg_score = sum(r['score'] for r in results) / num_games
        avg_max_tile = sum(r['max_tile'] for r in results) / num_games
        avg_moves = sum(r['moves'] for r in results) / num_games
        
        print(f"\n{agent.name} Results:")
        print(f"  Average Score: {avg_score:.1f}")
        print(f"  Average Max Tile: {avg_max_tile:.1f}")
        print(f"  Average Moves: {avg_moves:.1f}")
        print("-" * 60)

if __name__ == "__main__":
    # Test one game with verbose output
    # play_game(GreedyAgent(), verbose=True)
    
    # Compare agents
    compare_agents()