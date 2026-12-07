
from game.connectfour import ConnectFourState, ConnectFour

connectfour = ConnectFour()

state = connectfour.initial_state()
state.grid[0][0] = 1
state.grid[1][0] = -1
state.grid[2][0] = 1
state.grid[3][0] = -1
state.grid[4][0] = 1
state.grid[5][0] = -1

print(state.grid)
print(connectfour.legal_moves(state))
result = connectfour.next_states(state)
print(result)
print(connectfour.print_game(state))