"""
Navigation Manager

Manages navigation history and transitions between screens.
"""

from typing import List, Optional
from kivy import Logger


class NavigationManager:
    """
    Manages application navigation.

    Tracks navigation history, handles transitions,
    and provides back/forward navigation.
    """

    def __init__(self, shell):
        self.shell = shell
        self._history: List[str] = []
        self._current_index: int = -1
        self._max_history = 50

    def navigate(self, screen_name: str, **kwargs) -> None:
        """Navigate to a screen, updating history."""
        # If we're not at the end of history, truncate forward history
        if self._current_index < len(self._history) - 1:
            self._history = self._history[: self._current_index + 1]

        # Add to history
        self._history.append(screen_name)
        self._current_index = len(self._history) - 1

        # Trim history if too long
        if len(self._history) > self._max_history:
            self._history = self._history[-self._max_history :]
            self._current_index = len(self._history) - 1

        # Perform navigation
        self.shell.navigate_to(screen_name, **kwargs)

        Logger.debug(f"Navigation: Navigated to {screen_name}, history length: {len(self._history)}")

    def go_back(self) -> bool:
        """Navigate back in history."""
        if self._current_index > 0:
            self._current_index -= 1
            previous_screen = self._history[self._current_index]
            self.shell.navigate_to(previous_screen)
            Logger.debug(f"Navigation: Back to {previous_screen}")
            return True
        return False

    def go_forward(self) -> bool:
        """Navigate forward in history."""
        if self._current_index < len(self._history) - 1:
            self._current_index += 1
            next_screen = self._history[self._current_index]
            self.shell.navigate_to(next_screen)
            Logger.debug(f"Navigation: Forward to {next_screen}")
            return True
        return False

    def can_go_back(self) -> bool:
        """Check if can navigate back."""
        return self._current_index > 0

    def can_go_forward(self) -> bool:
        """Check if can navigate forward."""
        return self._current_index < len(self._history) - 1

    def get_history(self) -> List[str]:
        """Get navigation history."""
        return self._history.copy()

    def clear_history(self) -> None:
        """Clear navigation history."""
        self._history.clear()
        self._current_index = -1
        Logger.debug("Navigation: History cleared")