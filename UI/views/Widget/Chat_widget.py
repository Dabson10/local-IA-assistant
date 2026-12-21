from PyQt6.QtCore import Qt, QSize, pyqtSignal
from PyQt6.QtGui import QIcon, QMouseEvent
from PyQt6.QtSvgWidgets import QSvgWidget
from PyQt6.QtWidgets import (
    QHBoxLayout, QLabel, QPlainTextEdit, QPushButton,
    QVBoxLayout, QWidget, QScrollArea, QFrame,
    QStackedWidget, QGridLayout
)

class CardHistorial(QFrame):
    seleccionada = pyqtSignal(str)

    def __init__(self, chat_id: str, parent: QWidget | None = None):
        super().__init__(parent)
        self.chat_id = chat_id
        self.setObjectName("cardHistItem")
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self.seleccionada.emit(self.chat_id)
        super().mousePressEvent(event)