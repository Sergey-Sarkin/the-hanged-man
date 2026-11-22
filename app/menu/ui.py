from readchar import readkey as read

class UI:
    def __init__(self, menu_list: list[str]) -> None:
        self._menu_list = menu_list

    @classmethod
    def create(cls, menu_list: list[str]) -> UI:
        """Create a menu UI with the given items."""

        return cls(menu_list)

    def display_menu(self, current_index: int) -> None:
        """Display menu items and highlight the selected item."""

        for index, point in enumerate(self._menu_list):
            message = f"{point} <" if index == current_index else point
            print(message)

    @staticmethod
    def get_pressed_key() -> str:
        """Read and return a pressed key."""
        
        return read()