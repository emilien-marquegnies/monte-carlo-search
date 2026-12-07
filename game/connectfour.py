import os
from math import floor
from time import sleep

import numpy as np
from game.game import Game

SYMBOLS = {1: "X", -1: "O", 0: " "}
MIN_X = 0
MAX_X = 7
MIN_Y = 0
MAX_Y = 6
CONSECUTIVE_TO_WIN = 4


def cls():
    os.system('cls' if os.name=='nt' else 'clear')

class ConnectFourState:
    def __init__(self, last_played_location, grid, current_player = 1):
        self.last_played_location = last_played_location
        self.grid =grid
        self.current_player = current_player

    def copy(self):
        return ConnectFourState(self.last_played_location, np.copy(self.grid), self.current_player)

class ConnectFour(Game):

    def legal_moves(self, state : ConnectFourState):
        if self.result(state) is not None:
            return []

        column_sum = np.sum(np.abs(state.grid), axis=0)
        return column_sum


    def result(self, state: ConnectFourState):

        last_played = state.last_played_location
        last_player = state.current_player * -1

        if last_played is None:
            return None

        grid = state.grid

        directions = [
            (1,0),
            (0,1),
            (1,1),
            (-1,1)
        ]

        number_of_checks = CONSECUTIVE_TO_WIN *2 - 1

        for direction in directions:
            consecutive = 0
            for i in range(-floor(number_of_checks/2), floor(number_of_checks/2)):
                pos = (last_played[0] + direction[0] * i, last_played [1] * i)

                if pos[0] < MIN_Y or pos[0] >= MAX_Y or pos[1] < MIN_X or pos[1] >= MAX_Y:
                    continue

                if grid[pos[0], pos[1]]  == last_player:
                    consecutive+=1
                elif consecutive==CONSECUTIVE_TO_WIN:
                    return last_player
                else:
                    consecutive=0

        return None

    def next_states(self, state : ConnectFourState):
        legal_moves = self.legal_moves(state)
        possibilities = []

        for index, height in enumerate(legal_moves):
            if height >= 6:
                continue

            new_state = state.copy()
            new_state.grid[height][index] = self.current_player(state)
            new_state.last_played_location = (height, index)
            possibilities.append(new_state)
        return possibilities


    def play(self, state : ConnectFourState, move):
        legal_moves = self.legal_moves(state)
        height = legal_moves[move]

        if height >= 6:
            raise Exception("This column is already full")

        new_state = state.copy()
        new_state.grid[height, move] = self.current_player(state)
        new_state.last_played_location = (height, move)
        return new_state

    def current_player(self, state):
        return 1 if np.sum(state.grid) == 0 else -1


    def initial_state(self):
        return ConnectFourState(None, np.zeros((6,7), dtype=np.int_))

    def print_game(self, state):
        cls()

        separator = "*".join(["---"]*(MAX_X-MIN_X))
        for y in range(MAX_Y -1, MIN_Y-1, -1):

            for x in range(MIN_X, MAX_X):
                if x < MAX_X-1:
                    print(f" {SYMBOLS[state.grid[y][x]]} ", end="|")
            print()

            if y > 0:
                print(separator)
        indexes = " " + " | ".join( map(str,range(MIN_X+1, MAX_X+1)))
        print()
        print(indexes)


    def prompt_user(self, state):
        player = SYMBOLS[self.current_player(state)]

        while True:
                s = input(f"Joueur {player}, case ({MIN_X+1}-{MAX_X}) : ").strip()
                if s.isdigit() and MIN_X <= int(s) - 1 < MAX_X:
                    move = int(s) - 1
                    try:
                        return self.play(state, move)
                    except:
                        print("This column is full")