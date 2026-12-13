from PyQt6.QtCore import Qt
from ..paths import *
from PyQt6.QtWidgets import (
    QHBoxLayout, QLabel, QPlainTextEdit, QPushButton,
    QVBoxLayout, QWidget,
)

class ChatView(QWidget):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.setObjectName("areaChat")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        layout.addWidget(self.areaChat())

    def areaChat(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("areaChat")
        panel.setStyleSheet("""
        QWidget#areaChat {
            background-color: transparent;
        }
        """)
        panelLayout = QVBoxLayout(panel)

        panelLayout.addWidget(self.cardChat())
        panelLayout.addStretch()
        return panel

    def cardChat(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("cardChat")
        panel.setContentsMargins(16, 16, 16, 16)
        panel.setStyleSheet("""
        QWidget#cardChat {
            background-color: rgba(38, 46, 51, 0.75);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 16px;
        }
        QLabel#lblTitCab {
            background-color: transparent;
            color: #FFFFFF;
            font-size: 17px;
            font-weight: 600;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QLabel#lblSubCab {
            background-color: transparent;
            color: #CFD7DC;
            font-size: 12px;
            font-weight: 400;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QPlainTextEdit#inpChat {
            background-color: rgba(27, 32, 36, 0.90);
            color: #FFFFFF;
            border: 1px solid rgba(255, 255, 255, 0.20);
            border-radius: 14px;
            padding: 9px 14px;
            font-size: 13px;
            font-family: "Inter", "Segoe UI", sans-serif;
            selection-background-color: #7DD3FC;
            selection-color: #0B0C0E;
        }
        QPlainTextEdit#inpChat:focus {
            border: 1px solid #7DD3FC;
        }
        QPushButton#btnEnvio {
            background-color: #FFFFFF;
            color: #0B0C0E;
            border: none;
            border-radius: 16px;
            padding: 9px 20px;
            font-size: 12px;
            font-weight: 600;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QPushButton#btnEnvio:hover {
            background-color: #F4F6F8;
        }
        QPushButton#btnEnvio:pressed {
            background-color: #CFD7DC;
        }
        """)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setSpacing(14)

        cabecera = QHBoxLayout()

        contInfoChat = QVBoxLayout()
        contInfoChat.setSpacing(2)

        lblTitCab = QLabel("Nombre IA >|< Chat de prueba")
        lblTitCab.setObjectName("lblTitCab")
        lblSubCab = QLabel("Tono didactico y claro >|< 3 fuentes activas.")
        lblSubCab.setObjectName("lblSubCab")

        contInfoChat.addWidget(lblTitCab)
        contInfoChat.addWidget(lblSubCab)

        cabecera.addLayout(contInfoChat)

        # Contenedor con el chat

        # Contenedor con el input y mensaje de enviar.
        contEnvio = QHBoxLayout()
        contEnvio.setSpacing(10)

        inpChat = QPlainTextEdit()
        inpChat.setObjectName("inpChat")
        inpChat.setPlaceholderText("Escribe una pregunta.")
        inpChat.setMinimumHeight(10)
        inpChat.setMaximumHeight(120)

        btnEnvio = QPushButton("Enviar")
        btnEnvio.setObjectName("btnEnvio")
        btnEnvio.setMinimumHeight(38)

        # Agregamos los componentes a la cabecera.
        contEnvio.addWidget(inpChat)
        contEnvio.addWidget(btnEnvio, alignment=Qt.AlignmentFlag.AlignBottom)



        # Agregamos los otros componentes a el layout principal.
        panelLayout.addLayout(cabecera)
        panelLayout.addStretch()
        panelLayout.addLayout(contEnvio)
        return panel
