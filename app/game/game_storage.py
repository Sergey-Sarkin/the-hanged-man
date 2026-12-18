from json import JSONDecodeError, load
from pathlib import Path
from random import choice
import sys

class GameStorage:
    _words: list[dict[str, str]] | None = None
    _DEFAULT_WORD: dict[str, str] = {
        'word': 'кит', 
        'description': 'Самое крупное в мире морское млекопитающее, дышащее воздухом.'
    }

    @classmethod
    def create(
        cls
    ) -> GameStorage:
        """"""

        return cls()

    @staticmethod
    def _get_path_dir() -> Path:
        """Return the base directory for application resources."""

        if getattr(sys, "frozen", False):
            return Path(sys._MEIPASS)
        return Path(__file__).resolve().parent.parent.parent

    @classmethod
    def load_word(cls) -> dict[str, str]:
        """Return a random word and its description, using a fallback if needed."""

        if cls._words is None:
            path_dir = cls._get_path_dir()
            path_file = path_dir / "data" / "words.json"

            try:
                with path_file.open("r", encoding="utf-8") as file:
                    cls._words = load(file)
            except (FileNotFoundError, JSONDecodeError):
                cls._words = []

        if not cls._words:
            return cls._DEFAULT_WORD.copy()

        return choice(cls._words).copy()