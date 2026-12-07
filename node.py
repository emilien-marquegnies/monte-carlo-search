from __future__ import annotations

import numpy as np
import math

from game.game import Game


class Node:

    def __init__(self, game_state, game : Game, parent: Node | None = None) -> None:

        # Contain the actual grid of this game state
        self.game_state = game_state
        self.game = game

        # The parent of this node, only the root has a None parent
        self.parent = parent

        # A list of Node
        self.children = []

        # This node wins (W) and visits (N) count
        self.wins = 0
        self.visits = 1

    def is_leaf(self):
        return len(self.children) == 0

    def uct_score(self, c:int):
        if self.parent is None:
            return -1

        return(self.game.current_player(self.game_state) * -1 * self.wins / self.visits) + c * math.sqrt(math.log(self.parent.visits) / self.visits)

    def highest_uct_children(self,c: float) -> Node:
        max_children = max(self.children, key=lambda child: child.uct_score(c))
        return max_children

    def expansion(self):
        if self.game.result(self.game_state) is not None:
            return

        new_states = self.game.next_states(self.game_state)

        # Store children nodes data
        for state in new_states:
            self.children.append(Node(state, self.game, self))


    def rollout_children(self):
        total_wins = 0
        ended_state = self.game.result(self.game_state)
        current_node = self

        if ended_state is None:
            for index, child in enumerate(self.children):
                # Rollout the actual children
                current_state = child.game_state.copy()
                result = self.game.result(current_state)

                while result is None:
                    new_states = self.game.next_states(current_state)

                    if len(new_states) == 0:
                        return

                    print(new_states)
                    np.random.shuffle(new_states)
                    print(new_states)
                    current_state = new_states[0]
                    result = self.game.result(current_state)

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