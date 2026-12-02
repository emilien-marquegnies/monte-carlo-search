from ttt_state import TTTState
import numpy as np

def mcts(s0: TTTState, c: float):
    max_iterations = 10000

    for i in range(max_iterations):
        current_state = s0

        # Descente dans l'arbre
        while not current_state.is_leaf():
            current_state = current_state.highest_uct_children(c)

        current_state.expansion()
        current_state.rollout_children()

    return max(s0.children, key=lambda x: x.visits)




best_move = mcts(TTTState(None, np.array([[0,0,0],[0,0,0],[0,0,0]])), 0.5)

print(best_move.game_state)