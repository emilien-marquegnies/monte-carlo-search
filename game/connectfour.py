import os

import numpy as np
from game.game import Game

SYMBOLS = {1: "X", -1: "O", 0: " "}

def cls():
    os.system('cls' if os.name=='nt' else 'clear')

class ConnectFour(Game):

    def legal_moves(self, state):
        pass

    def result(self, state):
        pass

    def next_states(self, state):
        pass

    def play(self, state, move):
        pass

    def current_player(self, state):
        pass

    def initial_state(self):
        pass

    def print_game(self, state):
        pass

    def prompt_user(self, state):
        pass