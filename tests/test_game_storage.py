import json
from pathlib import Path

import pytest

from game.game_storage import GameStorage


@pytest.fixture
def storage(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> GameStorage:
    """Create isolated game storage for testing."""

    monkeypatch.setattr(
        GameStorage,
        "_get_path_dir",
        staticmethod(lambda: tmp_path),
    )

    monkeypatch.setattr(
        GameStorage,
        "_get_save_dir",
        staticmethod(lambda: tmp_path / "data" / "save"),
    )

    monkeypatch.setattr(GameStorage, "_words", None)

    return GameStorage.create()

def test_save_and_load_statistics(
    storage: GameStorage,
    tmp_path: Path
) -> None:
    """"""

    storage.save_statistics(3, 2, 3)

    path = tmp_path / "data" / "save" / "statistics.json"

    assert path.is_file()
    assert storage.load_statistics() == {
        "count_win": 3,
        "count_defeat": 2,
        "series": 3
    }

def test_load_statistics_without_file(
    storage: GameStorage,
) -> None:
    """"""

    assert storage.load_statistics() == {
        "count_win": 0,
        "count_defeat": 0,
        "series": 0
    }

def test_load_word(
    storage: GameStorage,
    tmp_path: Path
) -> None:
    """"""

    path = tmp_path / "data" / "word.json"
    path.parent.mkdir(parents=True)

    assert storage.load_word() == {
        "word": "кит",
        "description": "Самое крупное в мире морское млекопитающее, дышащее воздухом.",
    }