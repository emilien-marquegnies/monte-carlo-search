import os
import subprocess
import numpy as np
import click
from tqdm import tqdm


def reconstruct_full_game(game):
    full_game = "\n"
    current_sequence = ""

    for i in range(len(game) - 1):
        current_sequence += game[i]
        full_game += current_sequence + "\n"

    return full_game

def get_game_eval(game):
    full_game = reconstruct_full_game(game)
    output = subprocess.run(["./solver/c4solver", "-a", "-b", "./solver/7x6.book"], capture_output=True,
                            input=full_game, text=True)
    return output.stdout +f"{game}\n"

def load_evals(folder):
    game_list = os.listdir(folder)
    game_list = list(filter(lambda x : x.endswith(".txt"), game_list))
    iteration_games = dict()


    for filename in tqdm(game_list):
        iteration_count = filename.split(".")[0]
        game_evals = []

        with open(os.path.join(folder, filename)) as file:
            file_content = file.read()

            games = file_content.splitlines()

            for game in games:
                game_evals.append(get_game_eval(game))
        iteration_games[iteration_count] = "---\n".join(game_evals)

    return iteration_games

@click.command()
@click.argument('folder')
def analyse(folder):
    evaluations = load_evals(folder)
    for iteration in evaluations.keys():
        eval = evaluations[iteration]
        with open(os.path.join(folder,f"{iteration}.eval"), "w") as out:
            out.write(eval)



if __name__ == "__main__":
    analyse()
