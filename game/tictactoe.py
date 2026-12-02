import numpy as np
from game.game import Game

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

    def play(self, state, move): ...

    def current_player(self, state):
        return 1 if np.sum(state) == 0 else -1

    def initial_state(self):
        return np.array([[0, 0, 0], [0, 0, 0], [0, 0, 0]])