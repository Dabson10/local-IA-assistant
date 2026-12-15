from PyQt6.QtCore import Qt
from PyQt6.QtSvgWidgets import QSvgWidget

from ..paths import *
from PyQt6.QtWidgets import (
    QHBoxLayout, QLabel, QPlainTextEdit, QPushButton,
    QVBoxLayout, QWidget, QScrollArea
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
        panel.setFixedSize(895, 525)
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
        scrollArea = self.panelScroll()

        # Contenedor con el input y mensaje de enviar.
        contEnvio = QHBoxLayout()
        contEnvio.setSpacing(10)

        min_h = 45
        max_h = 120
        inpChat = QPlainTextEdit()
        inpChat.setObjectName("inpChat")
        inpChat.setPlaceholderText("Escribe una pregunta.")
        inpChat.setFixedHeight(min_h)

        def ajustarAltura() -> None:
            ancho_util = inpChat.viewport().width()
            if ancho_util > 0:
                inpChat.document().setTextWidth(ancho_util)

            lineas = max(1, inpChat.document().lineCount())
            alto_linea = inpChat.fontMetrics().lineSpacing()
            colchon = 20  # padding superior/inferior + bordes
            alto_calculado = (lineas * alto_linea) + colchon
            nuevo_alto = max(min_h, min(max_h, alto_calculado))
            inpChat.setFixedHeight(nuevo_alto)

        inpChat.textChanged.connect(ajustarAltura)
        btnEnvio = QPushButton("Enviar")
        btnEnvio.setObjectName("btnEnvio")
        btnEnvio.setMinimumHeight(38)

        # Agregamos los componentes a la cabecera.
        contEnvio.addWidget(inpChat)
        contEnvio.addWidget(btnEnvio, alignment=Qt.AlignmentFlag.AlignBottom)

        # Agregamos los otros componentes a el layout principal.
        panelLayout.addLayout(cabecera)
        panelLayout.addWidget(scrollArea)
        panelLayout.addLayout(contEnvio)
        return panel



    def panelScroll(self) -> QScrollArea:
        panel = QWidget()
        panel.setObjectName("lienzoChat")
        panelLayout = QVBoxLayout(panel)
        panelLayout.setContentsMargins(0, 4, 8, 4)

        chat = self.obtenerChats()

        #Si el chat esta vacio entonces mostramos el mensaje inicial.
        if not chat:
            panelLayout.addWidget(self.mensajeDefault())


        """"
        Para que se muestren los valores del respuestas necesitamos que guardar los valores en algo,
        en este caso en dos listas, una para las preguntas del usuario y otro para las respuestas.
        y despues lo recorremos y pintamos con las dos funciones que estab abajo.
        Mejor sera tener un diccionario y llave meter el nombre del chat y de llave una lsita con el chat.
        """""

        # Agregamos valores en el contenedor para mostrarlo.
        # for i in range(1, 2):
        #     # Usuario
        #     panelLayout.addWidget(self.mensajeUsuario(f"Como se hace un Hola mundo en python {i}"))
        #     # Respuesta
        #     panelLayout.addWidget(self.mensajeIA(f'Se realiza de esta manera: print("hola mundo") {i}', "JOI"))

        # Creamos y definimos ScrollArea
        scrollArea = QScrollArea()
        scrollArea.setObjectName("scrollChat")
        scrollArea.setStyleSheet("""
        QWidget#lienzoChat {
            background-color: transparent;
        }
        QScrollArea#scrollChat {
            background-color: transparent;
            border: none;
        }
        QScrollBar:vertical {
            background: transparent;
            width: 8px;
            margin: 2px;
        }
        QScrollBar::handle:vertical {
            background: rgba(255, 255, 255, 0.22);
            border-radius: 4px;
            min-height: 24px;
        }
        QScrollBar::handle:vertical:hover {
            background: rgba(125, 211, 252, 0.45);
        }
        QScrollBar::add-line:vertical,
        QScrollBar::sub-line:vertical {
        height: 0px;
        }
        """)
        scrollArea.setWidgetResizable(True)
        scrollArea.setWidget(panel)

        return scrollArea

    # Si la lista esta vacia entonces mostrará un mensaje default de
    #no tienes mensaje realiza una pregunta o algo asi.
    def mensajeDefault(self) -> QWidget:
        panel = QWidget()
        panelLayout = QVBoxLayout(panel)
        panelLayout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        panelLayout.setContentsMargins(0, 0, 0, 0)

        # Contenedor del saludo
        contTitulo = QHBoxLayout()

        icono = QSvgWidget(ruta_icono("saludo.svg"))
        icono.setFixedSize(40,40)
        icono.setObjectName("icono")

        lblSaludo = QLabel("Bienvenido David")

        contTitulo.addWidget(icono)
        contTitulo.addWidget(lblSaludo)

        #Contenedor de subtitulo
        lblExplicacion = QLabel("Ingrese una pregunta para iniciar el chat o continue con algun chat pasado")

        panelLayout.addStretch()
        panelLayout.addLayout(contTitulo)
        panelLayout.addWidget(lblExplicacion)
        panelLayout.addStretch()
        return panel

    def mensajeUsuario(self, mensaje: str)-> QWidget:
        panel = QWidget()
        panel.setObjectName("contMensaje")
        panel.setStyleSheet("""
        QWidget#contMensaje {
            background-color: transparent;
        }
        QWidget#contMensaje QLabel {
            background-color: #FFFFFF;
            color: #0B0C0E;
            border-radius: 14px;
            padding: 9px 14px;
            font-size: 13px;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        """)
        panelLayout = QHBoxLayout(panel)

        mensaje = QLabel(mensaje)
        mensaje.setWordWrap(True)
        mensaje.setObjectName("BurbujaUsuario")
        panelLayout.addStretch()
        panelLayout.addWidget(mensaje)
        return panel

    def mensajeIA(self, respuesta: str, nombreIA: str) -> QWidget:
        panel = QWidget()
        panel.setObjectName("burbujaIA")
        panel.setStyleSheet("""
                    QWidget#burbujaIA {
                        background-color: rgba(20, 23, 28, 0.90);
                        border: 1px solid rgba(255, 255, 255, 0.14);
                        border-radius: 14px;
                    }
                    QWidget#burbujaIA QLabel#nombreIA {
                        color: #7DD3FC;
                        background-color: transparent;
                        font-size: 11px;
                        font-weight: 600;
                        font-family: "Inter", "Segoe UI", sans-serif;
                    }
                    QWidget#burbujaIA QLabel#textoIA {
                        color: #F4F6F8;
                        background-color: transparent;
                        font-size: 13px;
                        font-family: "Inter", "Segoe UI", sans-serif;
                    }
                """)
        panelLayout = QVBoxLayout(panel)

        panelVLayout = QVBoxLayout()
        panelVLayout.addSpacing(4)
        panelVLayout.setContentsMargins(10, 5, 10, 15)

        lblRespuestaIA = QLabel(nombreIA)
        lblRespuestaIA.setObjectName("nombreIA")
        lblIaUser = QLabel(respuesta)
        lblIaUser.setObjectName("textoIA")

        panelVLayout.addWidget(lblRespuestaIA)
        panelVLayout.addWidget(lblIaUser)


        #Guardamos en el layout
        # panelLayout.addStretch()
        panelLayout.addLayout(panelVLayout)
        return panel


    # Obtener chats de BD.
    def obtenerChats(self) -> dict[str, list]:

        # chat = {
        #     "chat1" : {
        #         "titulo" : "Hola mundo",
        #         "mensajes" : [
        #             {"rol" : "Usuario", "texto" : "Realiza un hola mundo en python"},
        #             {"rol" : "ia", "texto" : "print(hola mundo)"}
        #         ]
        #     }
        # }
        chat = {}
        return chat



