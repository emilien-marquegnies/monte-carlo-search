from __future__ import annotations

import numpy as np
import math

class TTTState:

    def __init__(self, parent: TTTState|None = None, game_state = np.array([[0,0,0],[0,0,0],[0,0,0]])) -> None:

        # Contain the actual grid of this game state
        self.game_state = game_state

        # The parent of this node, only the root has a None parent
        self.parent = parent

        # A list of TTTState
        self.children = []

        # This node wins (W) and visits (N) count
        self.wins = 0
        self.visits = 1

    def is_leaf(self):
        return len(self.children) == 0


    def uct_score(self, c:int):
        if self.parent is None:
            return -1

        return(TTTState.current_player(self.game_state) * -1 * self.wins / self.visits) + c * math.sqrt(math.log(self.parent.visits) / self.visits)

    def highest_uct_children(self,c: float) -> TTTState:
        max_children = max(self.children, key=lambda child: child.uct_score(c))
        return max_children

    @staticmethod
    def ended(game_state) -> None|int:
        lines = np.concatenate([
            np.sum(game_state, axis=1), #Columns  sum
            np.sum(game_state, axis=0), #Lines sum
            [np.trace(game_state), #Diagonal sum
            np.trace(np.fliplr(game_state))] #Antidiagonal sum
        ])

        if np.any(lines == 3):
            return 1
        elif np.any(lines == -3):
            return -1
        elif not np.any(game_state == 0):
            return 0
        else:
            return None

    @staticmethod
    def current_player(game_state):
        return 1 if np.sum(game_state) == 0 else -1



    def expansion(self):
        player = TTTState.current_player(self.game_state)

        if TTTState.ended(self.game_state) is not None:
            return

        possibilities_coordinates = np.argwhere(self.game_state==0)
        possibility_count = possibilities_coordinates.shape[0]

        # Create possibility_count copies of the current grid
        possibilities_grid = np.tile(self.game_state, (possibility_count, 1, 1))

        # Modify each grid with possibilities_coordinates to create a new state
        possibilities_grid[np.arange(0, possibility_count, 1),possibilities_coordinates[:,0], possibilities_coordinates[:,1]] = player

        # Store children nodes data
        for new_child in possibilities_grid:
            self.children.append(TTTState(self, new_child))


    def rollout_children(self):
        total_wins = 0
        ended_state = TTTState.ended(self.game_state)
        current_node = self


        visit_count = 0
        if ended_state is None:

            for index, child in enumerate(self.children):
                # Rollout the actual children
                current_state = np.copy(child.game_state)
                result = TTTState.ended(current_state)

                while result is None:
                    possibilities = np.argwhere(current_state == 0)
                    np.random.shuffle(possibilities)
                    current_state[possibilities[0][0], possibilities[0][1]] = TTTState.current_player(current_state)
                    result = TTTState.ended(current_state)

                # Store result
                child.wins = result
                total_wins+=result
            visit_count = len(current_node.children)

        else:
            visit_count = 1
            total_wins = ended_state

        # Propagation back to root
        while current_node is not None:
            current_node.wins += total_wins
            current_node.visits += visit_count

            current_node = current_node.parent