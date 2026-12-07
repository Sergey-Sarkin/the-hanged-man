from .settings_state import SettingsState
from .ui import UI
from .complexity import Complexity
from utils import Utils
from .storage import Storage

class Settings:
    _COMPLEXITY_LIST = ["Ease", "Normal", "Hard"]

    def __init__(self, settings_state: list[str], current_complexity_point: int = 0) -> None:
        self._settings_state = SettingsState.create(settings_state)
        self._ui = UI.create(settings_state)
        self._current_complexity_point = current_complexity_point

    @classmethod
    def create(cls, settings_state: list[str], current_complexity_point: int = 0) -> Settings:
        """Create a menu with the given items."""

        return cls(settings_state, current_complexity_point)

    def _settings_loop(self) -> int:
        """Run the menu until an item is selected and return its index."""
        
        while not self._settings_state.is_enter:
            self._ui.display_settings(self._settings_state.point)
            self._settings_state.get_point(UI.get_pressed_key())
            Utils.clear_cmd()
        
        return self._settings_state.point

    def settings(self) -> str:

        while True:
            self._settings_state.is_enter = False

            match self._settings_loop():
                case 0:
                    complexity = Complexity.create(
                        self._COMPLEXITY_LIST,
                        self._current_complexity_point
                    )

                    self._current_complexity_point = (
                        complexity._complexity_loop()
                    )

                case 1:
                    storage = Storage(self._current_complexity_point)
                    storage.save()

                    return self._COMPLEXITY_LIST[
                        self._current_complexity_point
                    ]