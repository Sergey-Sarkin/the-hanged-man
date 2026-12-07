from readchar import key

from .ui import UI
from utils import Utils

class Complexity:
    _ENTER = key.ENTER
    _UP = key.UP
    _DOWN = key.DOWN
    
    def __init__(
        self,
        complexiti_list: list[str] = None,
        current_complexity_point: int = 0
    ) -> None:
        if not complexiti_list:
            raise ValueError("Incorrect complexity level")

        self._ui = UI.create(complexiti_list)
        self._complexiti_list = complexiti_list

        self._is_enter = False
        self._current_complexity_point = current_complexity_point

    @classmethod
    def create(
        cls,
        complexiti_list: list[str] = None,
        current_complexity_point: int = 0
    ) -> Complexity:
        """"""

        return cls(complexiti_list, current_complexity_point)

    def _get_point(
        self, 
        pressed_key: str
    ) -> None:
        """"""
        
        if pressed_key == self._ENTER:
            self._is_enter = True
        elif pressed_key == self._UP:
            self._current_complexity_point = (self._current_complexity_point - 1) % len(self._complexiti_list)
        elif pressed_key == self._DOWN:
            self._current_complexity_point = (self._current_complexity_point + 1) % len(self._complexiti_list)

    def _complexity_loop(
        self
    ) -> int:
        """"""
            
        while not self._is_enter:
            self._ui.display_complexity(self._current_complexity_point)
            self._get_point(self._ui.get_pressed_key())
            Utils.clear_cmd()

        return self._current_complexity_point