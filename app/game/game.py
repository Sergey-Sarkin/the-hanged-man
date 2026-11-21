from utils import Utils
from .game_state import GameState
from .storage import Storage
from .ui import UI

class Game:
    def __init__(self) -> None:
        self._word_data = Storage.load_word()
        self._game_state = GameState.create(self._word_data["word"], self._word_data["description"])
        self._ui = UI.create(self._game_state)

    @classmethod
    def create(cls) -> Game:
        return cls()

    def _loop(self) -> None:
        """Game loop"""

        while not self._game_state.is_over:
            self._ui.display()
            letter = UI.read_letter()

            Utils.clear_cmd()
            self._game_state.update_states(letter)

    def _game_loop(self) -> None:
        """Game game loop"""

        self._loop()
        self._ui.check_win()
        Utils.clear_cmd()

    def game(self) -> None:
        """Game"""

        Utils.clear_cmd()

        self._game_loop()