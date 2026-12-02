from abc import abstractmethod


class Game:
    @abstractmethod
    def legal_moves(self, state): ...

    @abstractmethod
    def result(self, state): ...

    @abstractmethod
    def play(self, state, move): ...

    @abstractmethod
    def next_states(self, state): ...

    @abstractmethod
    def current_player(self, state): ...

    @abstractmethod
    def initial_state(self): ...