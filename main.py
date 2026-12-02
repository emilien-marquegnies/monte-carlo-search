from time import perf_counter

from node import Node
import numpy as np

from game.tictactoe import TicTacToe

def mcts(s0: Node, c: float):
    start_time = perf_counter()
    while perf_counter() < start_time + .5:
        current_state = s0

        # Descente dans l'arbre
        while not current_state.is_leaf():
            current_state = current_state.highest_uct_children(c)

        current_state.expansion()
        current_state.rollout_children()

    return max(s0.children, key=lambda x: x.visits)


game = TicTacToe()
base_node = Node(game.initial_state(), game)
best_move = mcts(base_node, 0.5)

print(base_node.visits)
print(best_move.game_state)