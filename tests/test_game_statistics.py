import pytest

from game.game_statistics import GameStatistics

@pytest.fixture
def game_statistics() -> GameStatistics:
    """Create game statistics for testing."""

    return GameStatistics.create(0, 0, 0)

def test_init_statistics(
    game_statistics: GameStatistics
) -> None:
    """Test initial game statistics values."""

    assert game_statistics.count_win == 0
    assert game_statistics.count_defeat == 0
    assert game_statistics.series == 0

def test_streak_win(
    game_statistics: GameStatistics
) -> None:
    """Test counting consecutive wins."""

    game_statistics.update(True)
    game_statistics.update(True)
    game_statistics.update(True)

    assert game_statistics.count_win == 3
    assert game_statistics.count_defeat == 0
    assert game_statistics.series == 3

def test_win_and_defeat(
    game_statistics: GameStatistics
) -> None:
    """Test statistics updates after wins and defeats."""

    game_statistics.update(True)
    game_statistics.update(True)
    game_statistics.update(True)
    game_statistics.update(False)
    game_statistics.update(False)
    game_statistics.update(True)

    assert game_statistics.count_win == 4
    assert game_statistics.count_defeat == 2
    assert game_statistics.series == 1