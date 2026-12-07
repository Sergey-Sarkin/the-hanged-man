from json import JSONDecodeError, load
from pathlib import Path
from random import choice
from typing import Literal, TypeAlias
import sys

class Storage:
    _COMPLEXITY_TYPE: TypeAlias = Literal["Ease", "Normal", "Hard"]
    
    _COMPLEXITY_EASE = "Ease"
    _COMPLEXITY_NORMAL = "Normal"
    _COMPLEXITY_HARD = "Hard"

    _KEY_COMPLEXITY = "complexity"

    _PATH_DIR_DICT = "data/static"
    _FILE_NAME_DICT = "words.json"

    _DEFAULT_WORD_EASE: dict[str, str] = {
        "word": "автомобиль",
        "description": "Самоходное колесное транспортное средство с двигателем для перевозки людей",
        "complexity": "Ease"
    }
    _DEFAULT_WORD_NORMAL: dict[str, str] = {
        "word": "абажур",
        "description": "Колпак светильника, который направляет и смягчает свет.",
        "complexity": "Normal"
    }
    _DEFAULT_WORD_HARD: dict[str, str] = {
        "word": "аберрация",
        "description": "Отклонение оптической системы от идеального изображения или искажение восприятия.",
        "complexity": "Hard"
    }

    _words: list[dict[str, str]] | None = None

    def __init__(
            self, 
            complexity: _COMPLEXITY_TYPE = _COMPLEXITY_NORMAL
        ) -> None:
        if complexity not in (
            self._COMPLEXITY_EASE,
            self._COMPLEXITY_NORMAL,
            self._COMPLEXITY_HARD
        ):
            raise ValueError("Incorrect complexity level")
        
        self._complexity = complexity

    @staticmethod
    def _get_path_dir() -> Path:
        """Return the base directory for application resources."""

        if getattr(sys, "frozen", False):
            return Path(sys._MEIPASS)
        return Path(__file__).resolve().parent.parent.parent

    def _get_default_word(
        self
    ) -> dict[str, str]:
        """Return the default word for the selected difficulty."""

        match self._complexity:
            case self._COMPLEXITY_EASE:
                return self._DEFAULT_WORD_EASE
            case self._COMPLEXITY_NORMAL:
                return self._DEFAULT_WORD_NORMAL
            case self._COMPLEXITY_HARD:
                return self._DEFAULT_WORD_HARD
            case _:
                raise ValueError("Incorrect complexity level")

    def load_word(
        self
    ) -> dict[str, str]:
        """Return a random word and its description, using a fallback if needed."""

        cls = type(self)

        if cls._words is None:
            path_dir = cls._get_path_dir()
            path_file = path_dir / cls._PATH_DIR_DICT / cls._FILE_NAME_DICT

            try:
                with path_file.open("r", encoding="utf-8") as file:
                    data = load(file)

                cls._words = data if isinstance(data, list) else []

            except (FileNotFoundError, JSONDecodeError):
                cls._words = []

        filtered_words = [
            word
            for word in cls._words
            if isinstance(word, dict) 
            and word.get(cls._KEY_COMPLEXITY) == self._complexity
        ]

        if not filtered_words:
            return self._get_default_word().copy()

        return choice(filtered_words).copy()