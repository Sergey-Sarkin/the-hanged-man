from json import JSONDecodeError, load, dump
from pathlib import Path
from random import choice
import sys

class GameStorage:
    _STATISTICS = "statistics.json"

    _words: list[dict[str, str]] | None = None
    _DEFAULT_WORD: dict[str, str] = {
        'word': 'кит', 
        'description': 'Самое крупное в мире морское млекопитающее, дышащее воздухом.'
    }

    _DEFAULT_STATISTICS = {
        "count_win": 0,
        "count_defeat": 0,
        "series": 0
    }

    @classmethod
    def create(
        cls
    ) -> "GameStorage":
        """"""

        return cls()

    @staticmethod
    def _get_path_dir() -> Path:
        """Return the base directory for application resources."""

        if getattr(sys, "frozen", False):
            return Path(sys._MEIPASS)
        return Path(__file__).resolve().parent.parent.parent

    @staticmethod
    def _get_save_dir() -> Path:
        """Return the directory for persistent game saves."""

        if getattr(sys, "frozen", False):
            base_dir = Path(sys.executable).resolve().parent
        else:
            base_dir = Path(__file__).resolve().parent.parent.parent

        return base_dir / "data" / "save"

    def load_word(
        self
    ) -> dict[str, str]:
        """"""

        if self._words is None:
            path_dir = self._get_path_dir()
            path_file = path_dir / "data" / "words.json"

            try:
                with path_file.open("r", encoding="utf-8") as file:
                    self._words = load(file)
            except (FileNotFoundError, JSONDecodeError):
                self._words = []

        if not self._words:
            return self._DEFAULT_WORD.copy()

        return choice(self._words).copy()

    def save_statistics(
        self,
        count_win: int,
        count_defeat: int,
        series: int
    ) -> None:
        """"""

        path = self._get_save_dir() / self._STATISTICS

        path.parent.mkdir(parents=True, exist_ok=True)

        data = {
            "count_win": count_win,
            "count_defeat": count_defeat,
            "series": series
        }

        with path.open("w", encoding="utf-8") as file:
            dump(data, file, indent=4, ensure_ascii=False)

    def load_statistics(
        self
    ) -> dict[str, int]:
        """"""

        path = self._get_save_dir() / self._STATISTICS

        try:
            with path.open("r", encoding="utf-8") as file:
                data = load(file)

            return dict(data)

        except (FileNotFoundError, JSONDecodeError):

            return self._DEFAULT_STATISTICS