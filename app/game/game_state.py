class GameState:
    def __init__(self, word: str, description: str) -> None:
        self.secret_word = word
        self.display_word = ["_"] * len(word)
        self.description = description
        self.attempts = 5
        self.is_win = False
        self.is_over = False

        self._is_mistake = True

    @classmethod
    def create(cls, word: str, description: str) -> GameState:
        """Initial base game states"""

        return cls(word, description)

    def _update_display_word(self, letter: str) -> None:
        """Update display_word"""

        self._is_mistake = True

        for index, letter_secret in enumerate(self.secret_word):
            if letter == letter_secret:
                self.display_word[index] = letter
                self._is_mistake = False

    def _update_attempts(self) -> None:
        """Update attempts"""

        self.attempts -= 1 if self._is_mistake else 0
        self._is_mistake = False

    def _update_win(self) -> None:
        """Update is_win"""

        if "_" not in self.display_word:
            self.is_over = True
            self.is_win = True

    def _update_over(self) -> None:
        """Update is_over"""

        if self.attempts <= 0:
            self.is_over = True

    def update_states(self, letter: str) -> None:
        """Update game states"""

        if self.is_over:
            return

        self._update_display_word(letter)
        self._update_attempts()
        self._update_win()
        self._update_over()