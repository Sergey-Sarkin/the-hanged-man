class GameStatistics:
    """"""

    def __init__(
        self,
        count_win: int,
        count_defeat: int,
        series: int
    ) -> None:
        """Initialize game statistics."""

        self.count_win = count_win
        self.count_defeat = count_defeat
        self.series = series

    @classmethod
    def create(
        cls,
        count_win: int,
        count_defeat: int,
        series: int
    ) -> "GameStatistics":
        """Create game statistics with the given values.

            Args:
                count_win: Number of wins.
                count_defeat: Number of defeats.
                series: Current consecutive wins.

            Returns:
                GameStatistics: A new statistics instance.
        """

        return cls(
            count_win, 
            count_defeat, 
            series
        )

    def update(
        self,
        is_win: bool
    ) -> None:
        """Update statistics based on the round result.

            Args:
                is_win: Whether the player won the round.
        """

        if is_win: # победа
            self.count_win += 1
            self.series += 1
        else: # поражение
            self.count_defeat += 1
            self.series = 0