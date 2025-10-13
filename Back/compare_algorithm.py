import time
import tracemalloc
import random
from gamestate import GameState
from solver import dfs_search, astar_search
from checkmate import checkmate, checkmate_astar

def generate_random_board(size=8, num_pieces=5):
    """Generate a random board with a King and a few random pieces."""
    pieces = ['Q', 'R', 'B', 'P']
    board = [['.' for _ in range(size)] for _ in range(size)]
    
    # Place King randomly
    ky, kx = random.randint(0, size - 1), random.randint(0, size - 1)
    board[ky][kx] = 'K'
    
    # Place random pieces
    for _ in range(num_pieces):
        while True:
            y, x = random.randint(0, size - 1), random.randint(0, size - 1)
            if board[y][x] == '.':
                board[y][x] = random.choice(pieces)
                break
    return board, (ky, kx)

def board_to_string(board):
    return "\n".join(" ".join(row) for row in board)

def measure_runtime_and_space(func, *args, **kwargs):
    """Measure runtime and memory usage for a function call."""
    tracemalloc.start()
    start_time = time.perf_counter()
    result = func(*args, **kwargs)
    runtime = time.perf_counter() - start_time
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return result, runtime, peak / 1024  # convert bytes to KB

def compare_dfs_vs_astar():
    """Compare runtime and space between DFS and A* (solver)."""
    print("=== DFS vs A* (Solver) ===")
    board_size = 8
    board, king_pos = generate_random_board(board_size, num_pieces=4)
    remaining = {'Q': 1, 'R': 1, 'B': 1, 'P': 2}

    # Prepare state
    state = GameState(board_size)
    state.board = [row[:] for row in board]
    state.remaining_pieces = remaining.copy()
    state.used_positions = set((r, c) for r in range(board_size) for c in range(board_size) if board[r][c] != '.')
    state.used_positions.add(king_pos)

    print("Random Board:")
    print(board_to_string(board), "\n")

    # DFS
    _, dfs_time, dfs_mem = measure_runtime_and_space(dfs_search, state, king_pos)
    # A*
    _, astar_time, astar_mem = measure_runtime_and_space(astar_search, state, king_pos)

    print(f"DFS Runtime:  {dfs_time:.5f} sec | Memory: {dfs_mem:.2f} KB")
    print(f"A*  Runtime:  {astar_time:.5f} sec | Memory: {astar_mem:.2f} KB")

    print("\nResult: ", "A* is faster" if astar_time < dfs_time else "DFS is faster")
    print("Memory Efficient: ", "A*" if astar_mem < dfs_mem else "DFS", "\n")

def compare_bfs_vs_astar():
    """Compare runtime and space between BFS and A* (checkmate detection)."""
    print("=== BFS vs A* (Checkmate Detection) ===")
    board_size = 8
    board, king_pos = generate_random_board(board_size, num_pieces=5)

    print("Random Board:")
    print(board_to_string(board), "\n")
    board_str = board_to_string(board)

    # BFS (checkmate)
    _, bfs_time, bfs_mem = measure_runtime_and_space(checkmate, board_str)
    # A*
    _, astar_time, astar_mem = measure_runtime_and_space(checkmate_astar, board_str)

    print(f"BFS Runtime:  {bfs_time:.5f} sec | Memory: {bfs_mem:.2f} KB")
    print(f"A*  Runtime:  {astar_time:.5f} sec | Memory: {astar_mem:.2f} KB")

    print("\nResult: ", "A* is faster" if astar_time < bfs_time else "BFS is faster")
    print("Memory Efficient: ", "A*" if astar_mem < bfs_mem else "BFS", "\n")

if __name__ == "__main__":
    compare_dfs_vs_astar()
    compare_bfs_vs_astar()
