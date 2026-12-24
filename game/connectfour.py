import os
import random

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
    def __init__(self, last_played_location, grid, result=None):
        self.last_played_location = last_played_location
        self.grid =grid
        self.result = result

    def copy(self):
        return ConnectFourState(self.last_played_location, np.copy(self.grid), self.result)

class ConnectFour(Game):

    def legal_moves(self, state : ConnectFourState):
        if state.result is not None:
            return []

        column_sum = np.sum(np.abs(state.grid), axis=0)
        return column_sum


    def result(self, state: ConnectFourState):

        last_played = state.last_played_location
        last_player = self.current_player(state) * -1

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
            for i in range(-floor(number_of_checks/2), floor(number_of_checks/2)+1):
                pos = (last_played[0] + direction[0] * i, last_played[1] + direction[1]  * i)

                if pos[0] < MIN_Y or pos[0] >= MAX_Y or pos[1] < MIN_X or pos[1] >= MAX_X:
                    continue

                if grid[pos[0], pos[1]]  == last_player:
                    consecutive+=1

                    if consecutive == CONSECUTIVE_TO_WIN:
                        return last_player
                else:
                    consecutive=0


        if not np.any(grid[-1] == 0):
            return 0
        else:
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
            new_state.result = self.result(new_state)
            possibilities.append(new_state)
        return possibilities

    def random_next_state(self, state : ConnectFourState):
        legal_moves = self.legal_moves(state)
        if(np.shape(legal_moves)[0] == 0):
            return None

        legal_indexes = np.flatnonzero(legal_moves<6)

        index = random.choice(legal_indexes)
        height = legal_moves[index]

        new_state = state.copy()
        new_state.grid[height][index] = self.current_player(state)
        new_state.last_played_location = (height, index)
        new_state.result =  self.result(new_state)
        return new_state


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
        last_loc = state.last_played_location
        if last_loc is None:
            return 1

        return -1 * state.grid[last_loc[0]][last_loc[1]]

    def initial_state(self):

        return ConnectFourState(None, np.zeros((6,7), dtype=np.int_))

    def print_game(self, state):
        cls()

        separator = "*".join(["---"]*(MAX_X-MIN_X))
        for y in range(MAX_Y -1, MIN_Y-1, -1):

            for x in range(MIN_X, MAX_X):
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