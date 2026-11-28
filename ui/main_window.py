import ctypes
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QMainWindow,
    QStackedWidget,
    QWidget,
)

from core.app.screen_ids import Screen
from ui.screens.game import GameScreen
from ui.screens.home import HomeScreen

WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 600


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()

        self.setMinimumSize(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.setWindowTitle("Sudoku")

        self.center_window()

        self._setup_icon()
        self._setup_theme()
        self._setup_ui()

    def center_window(self) -> None:
        screen = QApplication.primaryScreen().availableGeometry()

        x = (screen.width() - WINDOW_WIDTH) // 2
        y = (screen.height() - WINDOW_HEIGHT) // 2

        self.move(x, y)

    def _setup_icon(self) -> None:
        base_dir = Path(__file__).resolve().parent.parent
        icon_path = base_dir / "ui" / "assets" / "icon.ico"

        self.setWindowIcon(QIcon(str(icon_path)))

        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
            "com.viradex.sudoku"
        )

    def _setup_theme(self) -> None:
        try:
            QApplication.styleHints().setColorScheme(Qt.ColorScheme.Dark)
        except AttributeError:
            pass

    def _setup_ui(self) -> None:
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        self.home_screen = HomeScreen(self)
        self.game_screen = GameScreen(self)

        self.home_screen.changed_screen.connect(self.go_to)
        self.game_screen.changed_screen.connect(self.go_to)

        self.stack = QStackedWidget()
        self.stack.addWidget(self.home_screen)
        self.stack.addWidget(self.game_screen)

        main_layout.addWidget(self.stack)
        self.stack.setCurrentIndex(0)

    def go_to(self, screen: Screen, payload: object | None = None) -> None:
        if screen is Screen.HOME:
            self.stack.setCurrentWidget(self.home_screen)
            self.home_screen.on_enter(payload)
        elif screen is Screen.GAME:
            self.stack.setCurrentWidget(self.game_screen)
            self.game_screen.on_enter(payload)
