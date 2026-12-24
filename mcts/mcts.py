from time import perf_counter

from mcts.node import Node


def mcts(s0: Node, c: float, iteration_count=100):
    while iteration_count >= 0:
        current_state = s0

        # Descente dans l'arbre
        while not current_state.is_leaf():
            current_state = current_state.highest_uct_children(c)

        current_state.expansion()
        current_state.rollout_children()
        iteration_count-=1

    return max(s0.children, key=lambda x: x.visits)