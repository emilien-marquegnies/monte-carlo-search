import unittest

import numpy as np

from ..connectfour import ConnectFour

class TestResultConnectFour(unittest.TestCase):
    def __init__(self, methodName: str = "runTest"):
        super().__init__(methodName)
        self.game = ConnectFour()

    def test_vertical_win_player_1(self):
        state_winning = self.game.initial_state()
        state_winning.grid = np.array([
            [1, -1, 0, 0, 0, 0, 0],
            [1, -1, 0, 0, 0, 0, 0],
            [1, -1, 0, 0, 0, 0, 0],
            [1, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
        ])
        state_winning.last_played_location = (3,0)

        self.assertEqual(self.game.result(state_winning), 1)

    def test_vertical_win_player_2(self):
        state_winning = self.game.initial_state()
        state_winning.grid = np.array([
            [1, 0, 0, 1, -1, 0, 0],
            [1, 0, 0, 0, -1, 0, 0],
            [1, 0, 0, 0, -1, 0, 0],
            [0, 0, 0, 0, -1, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
        ])
        state_winning.last_played_location = (3, 4)

        self.assertEqual(self.game.result(state_winning), -1)

    def test_horizontal_win_player_1(self):
        state_winning = self.game.initial_state()
        state_winning.grid = np.array([
            [1, 1, 1, 1, 0, 0, 0],
            [-1, -1, -1, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
        ])
        state_winning.last_played_location = (0, 3)

        self.assertEqual(self.game.result(state_winning), 1)

    def test_horizontal_win_player_2(self):
        state_winning = self.game.initial_state()
        state_winning.grid = np.array([
            [1, 1, 1, -1, -1, -1, -1],
            [1, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
        ])
        state_winning.last_played_location = (0, 6)

        self.assertEqual(self.game.result(state_winning), -1)

    def test_diagonal_win_player_1(self):
        state_winning = self.game.initial_state()
        state_winning.grid = np.array([
            [1, -1, -1, -1, 0, 0, -1],
            [0, 1, 1, 1, 0, 0, 0],
            [0, 0, 1, -1, 0, 0, 0],
            [0, 0, 0, 1, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
        ])
        state_winning.last_played_location = (3, 3)

        self.assertEqual(self.game.result(state_winning), 1)

    def test_diagonal_win_player_2(self):
        state_winning = self.game.initial_state()
        state_winning.grid = np.array([
            [-1, 1, 1, 1, 0, 0, 0],
            [0, -1, 1, 1, 0, 0, 0],
            [0, 0, -1, -1, 0, 0, 0],
            [0, 0, 0, -1, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
        ])
        state_winning.last_played_location = (3, 3)

        self.assertEqual(self.game.result(state_winning), -1)

    def test_anti_diagonal_win_player_1(self):
        state_winning = self.game.initial_state()
        state_winning.grid = np.array([
            [-1, 0, 0, -1, -1, -1, 1],
            [0, 0, 0, 1, 1, 1, 0],
            [0, 0, 0, -1, 1, 0, 0],
            [0, 0, 0, 1, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
        ])
        state_winning.last_played_location = (3, 3)
        self.game.print_game(state_winning)


        self.assertEqual(self.game.result(state_winning), 1)

    def test_anti_diagonal_win_player_2(self):
        state_winning = self.game.initial_state()
        state_winning.grid = np.array([
            [0, 0, 0, 1, 1, 1, -1],
            [0, 0, 0, 1, 1, -1, 0],
            [0, 0, 0, -1, -1, 0, 0],
            [0, 0, 0, -1, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
        ])
        state_winning.last_played_location = (3, 3)

        self.assertEqual(self.game.result(state_winning), -1)

    def test_diagonal_only_three_no_win(self):
        state = self.game.initial_state()
        state.grid = np.array([
            [1, -1, -1, 0, 0, 0, -1],
            [0, 1, 1, 0, 0, 0, 0],
            [0, 0, 1, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
        ])
        state.last_played_location = (2,2)

        self.assertIsNone(self.game.result(state))

    def test_diagonal_four_not_adjacent_no_win(self):
        state = self.game.initial_state()
        state.grid = np.array([
            [1, -1, -1, 1, -1, 0, 0],
            [0, 1, -1, 1, 1, 0, 0],
            [0, 0, 1, -1, -1, 0, 0],
            [0, 0, 0, -1, 1, 0, 0],
            [0, 0, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
        ])
        state.last_played_location = (4,4)

        self.assertIsNone(self.game.result(state))

    def test_anti_diagonal_only_three_no_win(self):
        state = self.game.initial_state()
        state.grid = np.array([
            [-1, 0, 0, 0, -1, -1, 1],
            [0, 0, 0, 0, 1, 1, 0],
            [0, 0, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
        ])
        state.last_played_location = (2,4)

        self.assertIsNone(self.game.result(state))

    def test_anti_diagonal_four_not_adjacent_no_win(self):
        state = self.game.initial_state()
        state.grid = np.array([
            [0, 0, -1, 1, -1, -1, 1],
            [0, 0, 1, 1, -1, 1, 0],
            [0, 0, -1, -1, 1, 0, 0],
            [0, 0, 1, -1, 0, 0, 0],
            [0, 0, 1, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
        ])
        state.last_played_location = (4,2)

        self.assertIsNone(self.game.result(state))