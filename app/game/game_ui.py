from readchar import readkey, key

from .game_state import GameState

class GameUI:
    _RUSSIAN_ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
    _ESC = key.ESC

    def __init__(self, game_state: GameState) -> None:
        self._game_state = game_state

    @classmethod
    def create(cls, game_state: GameState) -> GameUI:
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
    def read_letter(cls) -> str | bool:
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