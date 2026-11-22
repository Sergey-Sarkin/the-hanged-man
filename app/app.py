from game import Game
from menu import Menu
from utils import Utils

class App:
    _MENU_LIST = ["Играть", "Выйти"]

    def _loop(self) -> bool:
        self.menu = Menu.create(self._MENU_LIST)
        
        match self.menu.menu_loop():
            case 0:
                self.game = Game.create()
                self.game.game()
                return True
            case 1:
                return False
            case _:
                return False

    def run(self) -> None:
        Utils.clear_cmd()

        while self._loop(): pass