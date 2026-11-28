from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget

from ui.screens.base_screen import BaseScreen


class GameScreen(BaseScreen):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)

        self._setup_ui()

    def _setup_ui(self) -> None:
        self.desc = QLabel("")
        self.desc.setAlignment(Qt.AlignmentFlag.AlignCenter)

        vbox = QVBoxLayout(self)
        vbox.setContentsMargins(0, 0, 0, 0)
        vbox.addStretch()
        vbox.addWidget(self.desc)
        vbox.addStretch()

    def on_enter(self, payload: object) -> None:
        self.desc.setText(payload["difficulty"].name)
