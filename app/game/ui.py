from readchar import readkey

from .game_state import GameState

class UI:
    _RUSSIAN_ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

    def __init__(self, game_state: GameState) -> None:
        self._game_state = game_state
        self._letter = None

    @classmethod
    def create(cls, game_state: GameState) -> UI:
        """Create a UI instance for the given game state."""

        return cls(game_state)

    def display(self) -> None:
        """Display the current game state."""

        print(f"Подсказка: {self._game_state.description}")
        print(f"Слово: {' '.join(self._game_state.display_word)}")
        print(f"Попытки: {self._game_state.attempts}")

    def check_win(self) -> None:
        """Display the game result and wait for confirmation."""

        if self._game_state.is_win:
            print("Победа!")
        else:
            print(f"Поражение! Загаданное слово '{self._game_state.secret_word}'")
    
        input("Нажмите Enter, чтобы продолжить!")

    @classmethod
    def read_letter(cls) -> str:
        """Read and return a valid Russian letter."""

        print("Введите букву: ", end="", flush=True)

        while True:
            letter = readkey().lower().strip()

            if len(letter) == 1 and letter in cls._RUSSIAN_ALPHABET:
                break 

        print(letter)
        return letter