from readchar import key

class SettingsState:
    _ENTER = key.ENTER
    _UP = key.UP
    _DOWN = key.DOWN

    def __init__(self, settings_list: list["str"]) -> None:
        self.point = 0
        self.is_enter = False
        self._settings_list = settings_list

    @classmethod
    def create(cls, settings_list: list["str"]) -> SettingsState:
        """Create a menu state for the given menu items."""

        return cls(settings_list)

    def get_point(self, pressed_key: str) -> None:
        """Update the menu state based on the pressed key."""
    
        if pressed_key == self._ENTER:
            self.is_enter = True
        elif pressed_key == self._UP:
            self.point = (self.point - 1) % len(self._settings_list)
        elif pressed_key == self._DOWN:
            self.point = (self.point + 1) % len(self._settings_list)