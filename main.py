import math
from random import random
from time import perf_counter

import sys

from node import Node
import numpy as np

from game.tictactoe import TicTacToe
from game.connectfour import ConnectFour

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



if __name__ == '__main__':
    if(len(sys.argv) < 2):
        print("You have to provide the game type !")
        exit(1)

    match sys.argv[1]:
        case "tictactoe" | "ttt":
            game = TicTacToe()
        case "puissance4" | "connect4" | "p4" | "c4":
            game = ConnectFour()
        case _:
            print("Game unknown, choosing TicTacToe as default")
            game = TicTacToe()

    current_grid = game.initial_state()

    user_player = 1 if round(random()) == 0 else -1

    c = 0.5
    game.print_game(current_grid)

    while(game.result(current_grid) is None):
        if(game.current_player(current_grid) == user_player):
            current_grid = game.prompt_user(current_grid)
        else:
            root_node = Node(current_grid, game)
            current_grid = mcts(root_node, c).game_state

        game.print_game(current_grid)

    print(game.result(current_grid))