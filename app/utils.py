class Utils:

    @staticmethod
    def clear_cmd() -> None:
        """Clear the console using ANSI escape sequences."""

        print("\033[H\033[J", end="")