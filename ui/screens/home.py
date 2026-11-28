from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from core.app.screen_ids import Screen
from core.data.enums import Difficulty
from ui.screens.base_screen import BaseScreen


class HomeScreen(BaseScreen):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)

        self._setup_ui()

    def _setup_ui(self) -> None:
        self.title_font = QFont()
        self.title_font.setPointSize(24)
        self.title_font.setBold(True)

        self.desc_font = QFont()
        self.desc_font.setPointSize(14)

        self.title = QLabel("Welcome to Sudoku!")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title.setFont(self.title_font)

        self.desc = QLabel("Choose your difficulty level:")
        self.desc.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.desc.setFont(self.desc_font)

        self.easy_btn = QPushButton("Easy")
        self.easy_btn.setFixedSize(275, 45)
        self.easy_btn.setStyleSheet("font-size: 16px;")
        self.easy_btn.clicked.connect(
            lambda: self.go_to(Screen.GAME, {"difficulty": Difficulty.EASY})
        )

        self.medium_btn = QPushButton("Medium")
        self.medium_btn.setFixedSize(275, 45)
        self.medium_btn.setStyleSheet("font-size: 16px;")
        self.medium_btn.clicked.connect(
            lambda: self.go_to(Screen.GAME, {"difficulty": Difficulty.MEDIUM})
        )

        self.hard_btn = QPushButton("Hard")
        self.hard_btn.setFixedSize(275, 45)
        self.hard_btn.setStyleSheet("font-size: 16px;")
        self.hard_btn.clicked.connect(
            lambda: self.go_to(Screen.GAME, {"difficulty": Difficulty.HARD})
        )

        self.expert_btn = QPushButton("Expert")
        self.expert_btn.setFixedSize(275, 45)
        self.expert_btn.setStyleSheet("font-size: 16px;")
        self.expert_btn.clicked.connect(
            lambda: self.go_to(Screen.GAME, {"difficulty": Difficulty.EXPERT})
        )

        vbox = QVBoxLayout(self)
        vbox.setContentsMargins(0, 0, 0, 0)
        vbox.addStretch(1)
        vbox.addWidget(self.title)
        vbox.addSpacing(10)
        vbox.addWidget(self.desc)
        vbox.addSpacing(30)
        vbox.addWidget(self.easy_btn, alignment=Qt.AlignmentFlag.AlignCenter)
        vbox.addSpacing(5)
        vbox.addWidget(self.medium_btn, alignment=Qt.AlignmentFlag.AlignCenter)
        vbox.addSpacing(5)
        vbox.addWidget(self.hard_btn, alignment=Qt.AlignmentFlag.AlignCenter)
        vbox.addSpacing(5)
        vbox.addWidget(self.expert_btn, alignment=Qt.AlignmentFlag.AlignCenter)
        vbox.addStretch(2)
