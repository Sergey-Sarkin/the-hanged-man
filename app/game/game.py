from utils import Utils
from .game_state import GameState
from .storage import Storage
from .ui import UI

class Game:
    _LEVEL_HARD = "Hard"

    def __init__(self, complexity_level: str = "Normal") -> None:
        self._word_data = Storage(complexity_level).load_word()
        self._game_state = GameState.create(self._word_data["word"], self._word_data["description"])
        self._ui = UI.create(self._game_state)

    @classmethod
    def create(cls, complexity_level: str = "Normal") -> Game:
        """Create a new game instance."""

        return cls(complexity_level)

    def _loop(self) -> None:
        """Process player guesses until the game ends."""

        while not self._game_state.is_over:
            self._ui.display()
            letter = UI.read_letter()

            Utils.clear_cmd()
            self._game_state.update_states(letter)

    def _game_loop(self) -> None:
        """Run the game loop and display the final result."""

        self._loop()
        self._ui.check_win()
        Utils.clear_cmd()

    def game(self) -> None:
        """Start a game session."""

        Utils.clear_cmd()

        self._game_loop()