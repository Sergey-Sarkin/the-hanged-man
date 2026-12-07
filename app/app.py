from game import Game
from menu import Menu
from settings import Settings
from utils import Utils

class App:
    _MENU_LIST = ["Играть", "Настройки", "Выйти"]
    _SETTINGS_LIST = ["Выбор сложности", "Сохранить и выйти"]

    def __init__(self):
        self._complexity_level = "Normal"
        self._current_complexity_point = 0

    def _loop(self) -> bool:
        """One iteration of the application loop."""

        self.menu = Menu.create(self._MENU_LIST)
        
        match self.menu.menu_loop():
            case 0:
                self.game = Game.create(self._complexity_level)
                self.game.game()
                return True
            case 1:
                self.settings = Settings.create(self._SETTINGS_LIST, self._current_complexity_point)

                self._complexity_level = self.settings.settings()
                return True
            case 2:
                return False
            case _:
                return False

    def run(self) -> None:
        """Run the application."""

        Utils.clear_cmd()

        while self._loop(): pass