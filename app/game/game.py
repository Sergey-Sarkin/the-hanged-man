from readchar import key

from utils import Utils
from .game_state import GameState
from .game_storage import GameStorage
from .game_ui import GameUI

class Game:
    """Manage game rounds and coordinate game components."""

    def __init__(self) -> None:
        """Initialize the game controller."""

        self._game_state = None
        self._ui = None

        self._is_esc = False

    @classmethod
    def create(cls) -> "Game":
        """Create a new game instance.

        Returns:
            Game: A new game instance.
        """

        return cls()

    def _init_round(
        self
    ) -> None:
        """Init a new game round with a random word."""

        word_data = GameStorage.load_word()
        
        self._game_state = GameState.create(
            word_data["word"], 
            word_data["description"]
        )

        self._ui = GameUI.create(self._game_state)

    def _loop(self) -> None:
        """Process player guesses until the game ends."""

        while not self._game_state.is_over:
            self._ui.display()
            letter = GameUI.read_letter()

            Utils.clear_cmd()

            if letter == key.ESC:
                self._is_esc = True
                break

            self._game_state.update_states(letter)

    def _game_loop(self) -> None:
        """Run the game loop and display the final result."""

        self._init_round()
        self._loop()

        if self._is_esc:
            return

        self._ui.check_win()
        Utils.clear_cmd()

    def game(self) -> None:
        """Start a game session."""

        Utils.clear_cmd()

        while not self._is_esc: 
            self._game_loop()