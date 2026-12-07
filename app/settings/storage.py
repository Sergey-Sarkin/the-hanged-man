import json
from json import JSONDecodeError, load, dump
from pathlib import Path
from random import choice
from typing import Literal, TypeAlias
import sys

class Storage:
    _COMPLEXITY_TYPE: TypeAlias = Literal["Ease", "Normal", "Hard"]

    _PATH_DIR = "data/save"
    _FILE_NAME = "complexity.json"

    _COMPLEXITY_EASE = "Ease"
    _COMPLEXITY_NORMAL = "Normal"
    _COMPLEXITY_HARD = "Hard"

    _KEY_COMPLEXITY_POINT = "complexity_point"

    def __init__(
        self,
        current_complexity_point: int = 0,
    ) -> None:
        self._current_complexity_point = current_complexity_point

    @staticmethod
    def _get_path_dir() -> Path:
        """Return the base directory for application resources."""

        if getattr(sys, "frozen", False):
            return Path(sys._MEIPASS)
        return Path(__file__).resolve().parent.parent.parent

    def save(
        self
    ) -> None:
        """"""

        cls = type(self)

        path_file = cls._get_path_dir() / cls._PATH_DIR / cls._FILE_NAME

        settings = {cls._KEY_COMPLEXITY_POINT: self._current_complexity_point}

        path_file.parent.mkdir(parents=True, exist_ok=True)

        with path_file.open("w", encoding="utf-8") as file:
            dump(settings, file, indent=4, ensure_ascii=False)

    def load(
        self
    ) -> int:
        """"""

        cls = type(self)

        path_file = cls._get_path_dir() / cls._PATH_DIR / cls._FILE_NAME

        
        try:
            with path_file.open("r", encoding="utf-8") as file:
                settings = load(file)

            point = settings[cls._KEY_COMPLEXITY_POINT]

        except (FileNotFoundError, JSONDecodeError, KeyError, TypeError, ValueError):
            self._current_complexity_point = 1
            self.save()

        return point