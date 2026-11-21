from game import Game
from menu import Menu
from utils import Utils

def main():
    """Main function"""

    menu_list = ["Играть", "Выйти"]
    
    Utils.clear_cmd()
    while True:
        menu = Menu.create(menu_list)
        match menu.menu_loop():
            case 0:
                game = Game.create()
                game.game()
            case 1:
                return

if __name__ == "__main__":
    main()