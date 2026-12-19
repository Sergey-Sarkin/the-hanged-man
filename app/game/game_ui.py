from readchar import readkey, key

from .game_state import GameState
from .game_statistics import GameStatistics

class GameUI:
    _RUSSIAN_ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
    _ESC = key.ESC

    def __init__(
        self, 
        game_state: GameState, 
        game_statistics: GameStatistics
    ) -> None:
        """"""

        self._game_state = game_state
        self._game_statistics = game_statistics

    @classmethod
    def create(
        cls, 
        game_state: GameState,
        game_statistics: GameStatistics
    ) -> GameUI:
        """Create a UI instance for the given game state."""

        return cls(game_state, game_statistics)

    def display(
        self,
        is_round_win: bool | None
    ) -> None:
        """Display the current game state."""

        print(f"Количество побед: {self._game_statistics.count_win}")
        print(f"Количество поражений: {self._game_statistics.count_defeat}")
        print(f"Серия побед: {self._game_statistics.series}\n")

        if is_round_win is None:
            print("...\n")
        elif is_round_win:
            print("Победа!\n")
        else:
            print("Поражение!\n")

        print(f"Подсказка: {self._game_state.description}")
        print(f"Слово: {' '.join(self._game_state.display_word)}")
        print(f"Попытки: {self._game_state.attempts}")

    @classmethod
    def read_letter(
        cls
    ) -> str:
        """Read and return a valid Russian letter."""

        print("Введите букву: ", end="", flush=True)

        while True:
            letter = readkey().lower().strip()

            if letter == cls._ESC:
                break

            if len(letter) == 1 and letter in cls._RUSSIAN_ALPHABET:
                break 

        print(letter)
        return letter