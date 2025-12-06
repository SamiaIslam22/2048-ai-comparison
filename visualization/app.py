from flask import Flask, render_template, jsonify
from flask_socketio import SocketIO, emit
import time
import threading
import sys
import os

# Add parent directory to path so we can import game and agents
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from game.board import Board
from agents.random_agent import RandomAgent
from agents.greedy_agent import GreedyAgent
from agents.expectimax_agent import ExpectimaxAgent
app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'
socketio = SocketIO(app, cors_allowed_origins="*")

current_game = None
is_playing = False

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('start_game')
def handle_start_game(data):
    global current_game, is_playing
    
    agent_type = data.get('agent', 'greedy')
    
    if agent_type == 'random':
        agent = RandomAgent()
    elif agent_type == 'greedy':
        agent = GreedyAgent()
    elif agent_type == 'expectimax':
        agent = ExpectimaxAgent(max_depth=4)
    else:
        agent = GreedyAgent()
    
    current_game = Board()
    is_playing = True
    
    # Send initial board - convert numpy types to Python types
    emit('game_update', {
        'grid': current_game.grid.tolist(),
        'score': int(current_game.score),
        'max_tile': int(current_game.get_max_tile()),
        'game_over': False,
        'agent': agent.name
    })
    
    # Start playing in background thread
    threading.Thread(target=play_game_loop, args=(agent,)).start()

def play_game_loop(agent):
    global current_game, is_playing
    
    moves = 0
    
    while is_playing and not current_game.is_game_over():
        time.sleep(0.1)  # Delay so we can see moves
        
        move = agent.get_move(current_game)
        
        if move and current_game.move(move):
            current_game.add_random_tile()
            moves += 1
            
            # Send update to frontend - convert numpy types to Python types
            socketio.emit('game_update', {
                'grid': current_game.grid.tolist(),
                'score': int(current_game.score),
                'max_tile': int(current_game.get_max_tile()),
                'moves': moves,
                'last_move': move,
                'game_over': False,
                'agent': agent.name
            })
    
    # Game over - convert numpy types to Python types
    socketio.emit('game_update', {
        'grid': current_game.grid.tolist(),
        'score': int(current_game.score),
        'max_tile': int(current_game.get_max_tile()),
        'moves': moves,
        'game_over': True,
        'agent': agent.name
    })
    
    is_playing = False

@socketio.on('stop_game')
def handle_stop_game():
    global is_playing
    is_playing = False

if __name__ == '__main__':
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)