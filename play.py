from random import random
import sys

from mcts import mcts
from mcts.node import Node

from game.tictactoe import TicTacToe
from game.connectfour import ConnectFour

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

    while current_grid.result is None:
        if game.current_player(current_grid) == user_player:
            current_grid = game.prompt_user(current_grid)
        else:
            root_node = Node(current_grid, game)
            current_grid = mcts(root_node, c).game_state

        game.print_game(current_grid)

    print(current_grid.result)