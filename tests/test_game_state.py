import pytest

from game.game_state import GameState

@pytest.fixture
def game_state() -> "GameState":
    """Create a game state for testing."""

    return GameState.create("кот", "Домашнее животное.")

@pytest.fixture
def game_state_repeated_letters() -> "GameState":
    """Create a game state for testing."""

    return GameState.create("мама", "Близкий родственник.")

def test_correct_guess(game_state: GameState) -> None:
    """Test revealing a correctly guessed letter."""

    game_state.update_states("к")

    assert game_state.display_word == ["к", "_", "_"]
    assert game_state.attempts == 5
    assert game_state.is_win is False
    assert game_state.is_over is False

def test_incorrect_guess(game_state: GameState) -> None:
    """Test decreasing attempts after an incorrect guess."""

    game_state.update_states("я")

    assert game_state.display_word == ["_", "_", "_"]
    assert game_state.attempts == 4
    assert game_state.is_win is False
    assert game_state.is_over is False

def test_win(game_state: GameState) -> None:
    """Test winning after all letters are revealed."""

    game_state.update_states("к")
    game_state.update_states("о")
    game_state.update_states("т")

    assert game_state.display_word == ["к", "о", "т"]
    assert game_state.attempts == 5
    assert game_state.is_win is True
    assert game_state.is_over is True

def test_defeat(game_state: GameState) -> None:
    """Test losing after all attempts are exhausted."""

    game_state.update_states("й")
    game_state.update_states("ц")
    game_state.update_states("у")
    game_state.update_states("е")
    game_state.update_states("н")

    assert game_state.display_word == ["_", "_", "_"]
    assert game_state.attempts == 0
    assert game_state.is_win is False
    assert game_state.is_over is True

def test_repeated_letters(game_state_repeated_letters: GameState) -> None:
    """Test revealing all occurrences of a repeated letter."""

    game_state_repeated_letters.update_states("м")

    assert game_state_repeated_letters.display_word == ["м", "_", "м", "_"]
    assert game_state_repeated_letters.attempts == 5
    assert game_state_repeated_letters.is_win is False
    assert game_state_repeated_letters.is_over is False

def test_guess_after_game_over(game_state: GameState) -> None:
    """Test that guesses do not change a completed game."""

    for letter in "йцуен":
        game_state.update_states(letter)

    game_state.update_states("к")

    assert game_state.display_word == ["_", "_", "_"]
    assert game_state.attempts == 0
    assert game_state.is_win is False
    assert game_state.is_over is True