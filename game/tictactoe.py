import os

import numpy as np
from game.game import Game

SYMBOLS = {1: "X", -1: "O", 0: " "}

def cls():
    os.system('cls' if os.name=='nt' else 'clear')

class TicTacToe(Game):

    def legal_moves(self, state):
        if self.result(state) is not None:
            return []

        return np.argwhere(state == 0)

    def result(self, state):
        lines = np.concatenate([
            np.sum(state, axis=1), #Columns  sum
            np.sum(state, axis=0), #Lines sum
            [np.trace(state), #Diagonal sum
            np.trace(np.fliplr(state))] #Antidiagonal sum
        ])

        if np.any(lines == 3):
            return 1
        elif np.any(lines == -3):
            return -1
        elif not np.any(state == 0):
            return 0
        else:
            return None

    def next_states(self, state):
        player = self.current_player(state)

        possibilities = self.legal_moves(state)
        possibility_count = possibilities.shape[0]

        # Create possibility_count copies of the current grid
        possibilities_grid = np.tile(state, (possibility_count, 1, 1))

        # Modify each grid with possibilities_coordinates to create a new state
        possibilities_grid[np.arange(0, possibility_count, 1),possibilities[:,0], possibilities[:,1]] = player

        return possibilities_grid

    def play(self, state, move):
        new_state = np.copy(state)
        new_state[move[0],move[1]] = self.current_player(state)
        return new_state

    def current_player(self, state):
        return 1 if np.sum(state) == 0 else -1

    def initial_state(self):
        return np.array([[0, 0, 0], [0, 0, 0], [0, 0, 0]])


    def print_game(self, state):
        cls()
        cells = [SYMBOLS[v] if v != 0 else str(i + 1) for i, v in enumerate(state.flatten())]
        for r in range(3):
            print(" " + " | ".join(cells[3 * r:3 * r + 3]))
            if r < 2:
                print("---+---+---")
        print()

    def prompt_user(self, state):
        legal = {tuple(m) for m in self.legal_moves(state)}
        player = SYMBOLS[self.current_player(state)]
        while True:
            s = input(f"Joueur {player}, case (1-9) : ").strip()
            if s.isdigit() and 1 <= int(s) <= 9:
                move = divmod(int(s) - 1, 3)
                if move in legal:
                    return self.play(state, move)
            print("Coup invalide.")