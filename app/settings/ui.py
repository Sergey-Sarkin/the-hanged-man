from readchar import readkey as read

class UI:
    def __init__(self, settings_list: list[str]) -> None:
        self._settings_list = settings_list

    @classmethod
    def create(cls, settings_list: list[str]) -> UI:
        """Create a settings menu UI with the given items."""

        return cls(settings_list)

    def display_settings(self, current_index: int) -> None:
        """Display settings menu items and highlight the selected item."""

        for index, point in enumerate(self._settings_list):
            message = f"{point} <" if index == current_index else point
            print(message)

    def display_complexity(
        self, 
        current_index: int
    ) -> None:
        """"""
    
        for index, point in enumerate(self._settings_list):
            message = f"{point} <" if index == current_index else point
            print(message)

    @staticmethod
    def get_pressed_key() -> str:
        """Read and return a pressed key."""
        
        return read()