import random
import subprocess
from concurrent.futures.process import ProcessPoolExecutor
from itertools import repeat

import numpy as np

from mcts import mcts
from mcts.node import Node

from game.connectfour import ConnectFour
import matplotlib.pyplot as plt

def play_mcts_vs_mcts(iteration, seed):
    random.seed = seed
    current_state_text = ""
    current_state = game.initial_state()

    total_played_moves = 0
    accurate_prediction = 0

    while current_state.result is None:

        output = subprocess.run(["./solver/c4solver", "-a", "-b", "./solver/7x6.book"], capture_output=True,
                                input=current_state_text + "\n", text=True)
        move_evaluations = np.fromstring(output.stdout, dtype=np.int_, sep=" ")[-7:]
        best_evaluation = np.max(move_evaluations)

        if (output.stderr and "Invalid move" in output.stderr):
            print("INVALID MOVE")
            exit(1)

        root_node = Node(current_state, game)
        result = mcts(root_node, c, iteration)
        current_state = result.game_state
        total_played_moves += 1

        if result is not None:
            current_state = result.game_state
            current_state_text += str(current_state.last_played_location[1] + 1)
            if best_evaluation == move_evaluations[current_state.last_played_location[1]]:
                accurate_prediction += 1
    return accurate_prediction / total_played_moves

if __name__ == '__main__':
    game = ConnectFour()
    iterations_counts = np.geomspace(10, 5000, dtype=np.int_, num=10)
    accuracies = np.zeros(np.shape(iterations_counts)[0])
    c = 0.5

    n = 40

    for index, iteration in enumerate(iterations_counts):
        with ProcessPoolExecutor(n) as executor:
            results = executor.map(play_mcts_vs_mcts, repeat(iteration, n), range(n))
            accuracies[index] = sum(results) / n
            print(f"{index}/50 ({iteration}) : {accuracies[index]}")

    plt.plot(iterations_counts, accuracies)
    plt.show()


