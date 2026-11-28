from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget

from core.app.screen_ids import Screen


class BaseScreen(QWidget):
    changed_screen = Signal(Screen, object)

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)

    def go_to(self, screen: Screen, payload: object | None = None) -> None:
        self.changed_screen.emit(screen, payload)

    def on_enter(self, payload: object | None = None) -> None:
        pass
