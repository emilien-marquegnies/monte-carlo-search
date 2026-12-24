import os
import random
from concurrent.futures.process import ProcessPoolExecutor
from itertools import repeat
import click

import numpy as np

from mcts.mcts import mcts
from mcts.node import Node

from game.connectfour import ConnectFour
from tqdm import tqdm
game = ConnectFour()


def play_mcts_vs_mcts(c, iteration, seed):
    random.seed(seed)
    current_state_text = ""
    current_state = game.initial_state()

    total_played_moves = 0

    while current_state.result is None:
        root_node = Node(current_state, game)
        result = mcts(root_node, c, iteration)
        current_state = result.game_state
        total_played_moves += 1

        if result is not None:
            current_state = result.game_state
            current_state_text += str(current_state.last_played_location[1] + 1)

    return current_state_text





@click.command()
@click.option('--c', default=0.5, help='Value of constant c')
@click.option('--n', default=20,help='The amount of simulations per iterations')
@click.option('--start', default=10,  help='The start value of geomspace')
@click.option('--end', default=1000, help='The end value of geomspace')
@click.option('--count', default=20, help='The number of sample in the geospace')
def generate(c, n, start, end, count):
    iterations_counts = np.geomspace(start, end, dtype=np.int_, num=count)
    total_iterations = np.sum(iterations_counts)


    path = f".generated-games/{c}-{n}|{start}-{end}-{count}"

    os.makedirs(path, exist_ok=True)

    progress = tqdm(total=total_iterations*n)
    for index, iteration in enumerate(iterations_counts):
        with ProcessPoolExecutor(n) as executor:
            results = ""
            for result in executor.map(play_mcts_vs_mcts, repeat(c, n), repeat(iteration, n), range(n)):
                progress.update(iteration)
                results+=result+"\n"

            with open(f"{path}/{iteration}.txt", "a") as file:
                file.write(results)

if __name__ == '__main__':
    generate()