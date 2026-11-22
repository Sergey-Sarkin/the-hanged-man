from .menu_state import MenuState
from .ui import UI
from utils import Utils

class Menu:
    def __init__(self, menu_list: list[str]) -> None:
        self._menu_state = MenuState.create(menu_list)
        self._ui = UI.create(menu_list)

    @classmethod
    def create(cls, menu_list: list[str]) -> Menu:
        """Create a menu with the given items."""

        return cls(menu_list)

    def menu_loop(self) -> int:
        """Run the menu until an item is selected and return its index."""
        
        while not self._menu_state.is_enter:
            self._ui.display_menu(self._menu_state.point)
            self._menu_state.get_point(UI.get_pressed_key())
            Utils.clear_cmd()
        
        return self._menu_state.point