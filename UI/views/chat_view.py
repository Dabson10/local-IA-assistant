from PyQt6.QtCore import Qt, QSize, pyqtSignal
from PyQt6.QtGui import QIcon, QMouseEvent
from PyQt6.QtSvgWidgets import QSvgWidget
from ..paths import *
from .Widget import CardHistorial
from PyQt6.QtWidgets import (
    QHBoxLayout, QLabel, QPlainTextEdit, QPushButton,
    QVBoxLayout, QWidget, QScrollArea, QFrame,
    QStackedWidget, QGridLayout
)

class ChatView(QWidget):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.setObjectName("areaChat")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.chatSeleccionado = dict()
        self.chats = dict()
        self.ubicadoEn = 0
        layout.addWidget(self.areaChat())
        self.crearNuevoChat()

    def areaChat(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("areaChat")
        panel.setStyleSheet("""
        QWidget#areaChat {
            background-color: transparent;
        }
        """)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setContentsMargins(0, 0, 0, 0)

        panelLayout.addWidget(self.cardChat())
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
        
        QPushButton#btnCambio {
            background-color: rgba(255, 255, 255, 0.05);
            color: #FFFFFF;
            border: 1px solid rgba(255, 255, 255, 0.20);
            border-radius: 14px;
            padding: 6px 14px;
            font-size: 12px;
            font-weight: 500;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QPushButton#btnCambio:hover {
            background-color: rgba(255, 255, 255, 0.15);
        }
        QPushButton#btnCambio[activo="true"] {
            background-color: rgba(125, 211, 252, 0.18);
            border: 1px solid rgba(125, 211, 252, 0.45);
            color: #7DD3FC;
            font-weight: 600;
        }
        QPushButton#btnNuevo {
            background-color: rgba(20, 23, 28, 0.85);
            color: #FFFFFF;
            border: 1px solid rgba(255, 255, 255, 0.20);
            border-radius: 14px;
            padding: 6px 14px;
            font-size: 12px;
            font-weight: 600;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QPushButton#btnNuevo:hover {
            background-color: rgba(255, 255, 255, 0.14);
        }
        QPushButton#btnNuevo:pressed {
            background-color: rgba(255, 255, 255, 0.22);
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
        QFrame#panelCambio {
            background-color: rgba(24, 29, 33, 0.96);
            border: 1px solid rgba(255, 255, 255, 0.18);
            border-radius: 12px;
        }
        QWidget#panelHistorial {
            background-color: rgba(20, 23, 28, 0.60);
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 14px;
        }
        QLabel#lblHistEncabezado {
            background-color: transparent;
            color: #FFFFFF;
            font-size: 13px;
            font-weight: 600;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QLabel#lblHistBadge {
            background-color: rgba(255, 255, 255, 0.10);
            color: #CFD7DC;
            border-radius: 10px;
            padding: 3px 10px;
            font-size: 11px;
            font-family: "JetBrains Mono", "Consolas", monospace;
        }
        QFrame#cardHistItem {
            background-color: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 10px;
        }
        QFrame#cardHistItem:hover {
            background-color: rgba(255, 255, 255, 0.10);
            border: 1px solid rgba(125, 211, 252, 0.40);
        }
        QFrame#cardHistItem[activo="true"] {
            background-color: rgba(125, 211, 252, 0.12);
            border: 1px solid rgba(125, 211, 252, 0.55);
        }
        QLabel#lblHistTitulo {
            background-color: transparent;
            color: #FFFFFF;
            font-size: 12px;
            font-weight: 600;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QLabel#lblHistPreview {
            background-color: transparent;
            color: #CFD7DC;
            font-size: 12px;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QLabel#lblHistMeta {
            background-color: transparent;
            color: #7DD3FC;
            font-size: 11px;
            font-family: "JetBrains Mono", "Consolas", monospace;
        }
        QWidget#cardBienvenida {
            background-color: rgba(20, 23, 28, 0.80);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 16px;
        }
        QLabel#lblSaludo {
            background-color: transparent;
            color: #FFFFFF;
            font-size: 17px;
            font-weight: 600;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QLabel#lblExplicacion {
            background-color: transparent;
            color: #CFD7DC;
            font-size: 12px;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        """)
        panel.setMinimumHeight(480)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setSpacing(14)

        cabecera = QHBoxLayout()

        contInfoChat = QVBoxLayout()
        contInfoChat.setSpacing(2)

        self.lblTitCab = QLabel("Nombre IA >|< Chat de prueba")
        self.lblTitCab.setObjectName("lblTitCab")
        self.lblSubCab = QLabel("Tono didactico y claro >|< 3 fuentes activas.")
        self.lblSubCab.setObjectName("lblSubCab")

        contInfoChat.addWidget(self.lblTitCab)
        contInfoChat.addWidget(self.lblSubCab)

        contBtnHist = QHBoxLayout()
        contBtnHist.setSpacing(8)

        self.btnCambio = QPushButton(QIcon(ruta_icono("history.svg")), "Historial")
        self.btnCambio.setIconSize(QSize(15, 15))
        self.btnCambio.setObjectName("btnCambio")
        self.btnCambio.setProperty("activo", False)
        self.btnCambio.clicked.connect(self.cambiarVista)

        self.btnNuevo = QPushButton(QIcon(ruta_icono("plus.svg")), "Nuevo Chat")
        self.btnNuevo.setIconSize(QSize(15, 15))
        self.btnNuevo.setObjectName("btnNuevo")
        self.btnNuevo.clicked.connect(self.crearNuevoChat)

        contBtnHist.addWidget(self.btnCambio)
        contBtnHist.addWidget(self.btnNuevo)

        cabecera.addLayout(contInfoChat)
        cabecera.addStretch()
        cabecera.addLayout(contBtnHist)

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
        self.btnEnvio = QPushButton("Enviar")
        self.btnEnvio.setObjectName("btnEnvio")
        self.btnEnvio.setMinimumHeight(38)
        self.btnEnvio.clicked.connect(lambda: self.enviarMensaje(inpChat.toPlainText().strip()))

        # Agregamos los componentes a la cabecera.
        contEnvio.addWidget(inpChat)
        contEnvio.addWidget(self.btnEnvio, alignment=Qt.AlignmentFlag.AlignBottom)

        # Agregamos los otros componentes a el layout principal.
        panelLayout.addLayout(cabecera)
        panelLayout.addWidget(scrollArea)
        panelLayout.addLayout(contEnvio)
        return panel

    def mostrarHistorial(self) -> QWidget:
        panel = QWidget()
        return panel

    def enviarMensaje(self, mensaje:str) -> None:
        # Validamos que el mensaje ingresado no este vacio.
        if mensaje == "":
            print("Ingrese un mensaje")
            return

        #Ahora debemos de enviar un mensaje, pero antes debemos saber si es para un chat nuevo
        # o uno ya existente.
        print(f"Se guardara chat en: {self.ubicadoEn}")

        mensajes = self.chats[self.ubicadoEn]["mensajes"]

        print(mensajes)
        mensajes.append({
            "id" : self.ubicadoEn,
            "rol": "usuario",
            "texto": mensaje,
            "orden": self.ubicadoEn
        })
        print(f"2. {mensajes}")
        self.recargarMensajes()



        # Como no esta vacio entonces procedemos con la pregunta.

    def panelHistorial(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("panelHistorial")
        panelLayout = QVBoxLayout(panel)
        panelLayout.setContentsMargins(16, 16, 16, 16)
        panelLayout.setSpacing(12)

        cabeceraHist = QHBoxLayout()
        cabeceraHist.setSpacing(8)

        lblHistEncabezado = QLabel("Historial en cuadrícula")
        lblHistEncabezado.setObjectName("lblHistEncabezado")
        self.lblHistBadge = QLabel(f"SQLite local · {len(self.chats)} chats")
        self.lblHistBadge.setObjectName("lblHistBadge")

        cabeceraHist.addWidget(lblHistEncabezado)
        cabeceraHist.addWidget(self.lblHistBadge)
        cabeceraHist.addStretch()

        self.gridHistorial = QGridLayout()
        self.gridHistorial.setSpacing(12)
        self.poblarGridHistorial()

        panelLayout.addLayout(cabeceraHist)
        panelLayout.addLayout(self.gridHistorial)
        panelLayout.addStretch()
        return panel

    def poblarGridHistorial(self) -> None:
        while self.gridHistorial.count():
            item = self.gridHistorial.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()

        self.lblHistBadge.setText(f"SQLite local · {len(self.chats)} chats")

        for idx, (chat_id, chat) in enumerate(self.chats.items()):
            card = CardHistorial(str(chat_id))
            card.setProperty("activo", str(chat_id) == str(self.ubicadoEn))
            card.seleccionada.connect(self.seleccionarChat)

            cardLayout = QVBoxLayout(card)
            cardLayout.setContentsMargins(12, 12, 12, 12)
            cardLayout.setSpacing(6)

            lblTitulo = QLabel(chat["titulo"])
            lblTitulo.setObjectName("lblHistTitulo")
            lblTitulo.setWordWrap(True)

            mensajes = chat.get("mensajes", [])
            preview_texto = mensajes[0]["texto"] if mensajes else "Sin mensajes aún"
            lblPreview = QLabel(preview_texto)
            lblPreview.setObjectName("lblHistPreview")
            lblPreview.setWordWrap(True)

            fecha_corta = chat.get("fecha_actualizacion", "")[:16]
            lblMeta = QLabel(f"{fecha_corta} · {len(mensajes)} msgs")
            lblMeta.setObjectName("lblHistMeta")

            cardLayout.addWidget(lblTitulo)
            cardLayout.addWidget(lblPreview)
            cardLayout.addStretch()
            cardLayout.addWidget(lblMeta)

            self.gridHistorial.addWidget(card, idx // 3, idx % 3)

    def panelScroll(self) -> QScrollArea:
        panel = QWidget()
        panel.setObjectName("lienzoChat")
        panelLayout = QVBoxLayout(panel)
        panelLayout.setContentsMargins(0, 4, 8, 4)

        # Creamos y definimos ScrollArea
        self.scrollArea = QScrollArea()
        self.scrollArea.setObjectName("scrollChat")
        self.scrollArea.setStyleSheet("""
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
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setWidget(panel)

        # Cargamos los chats y armamos el stack (chat / historial) dentro del lienzo.
        self.obtenerChats()
        self.stack = QStackedWidget(panel)

        self.vistaChat = self.cardMensajeODefault()
        self.vistaHistorial = self.panelHistorial()

        self.stack.addWidget(self.vistaChat)
        self.stack.addWidget(self.vistaHistorial)
        self.stack.setCurrentIndex(0)

        panelLayout.addWidget(self.stack)

        return self.scrollArea

    def actualizarVistaHistorial(self, mostrar: bool) -> None:
        if mostrar:
            self.poblarGridHistorial()
            self.stack.setCurrentIndex(1)
            self.btnCambio.setText("Regresar")
            self.btnCambio.setProperty("activo", True)
        else:
            self.stack.setCurrentIndex(0)
            self.btnCambio.setText("Historial")
            self.btnCambio.setProperty("activo", False)

        self.btnCambio.style().unpolish(self.btnCambio)
        self.btnCambio.style().polish(self.btnCambio)
        self.scrollArea.verticalScrollBar().setValue(0)

    def cambiarVista(self) -> None:
        mostrandoHistorial = self.stack.currentIndex() == 1
        self.actualizarVistaHistorial(not mostrandoHistorial)

    def seleccionarChat(self, chat_id: str) -> None:
        self.ubicadoEn = chat_id
        self.chatSeleccionado = self.chats.get(str(chat_id), {})
        self.recargarMensajes()
        self.actualizarVistaHistorial(False)

    # Funcion que valida el ultimo espacio del chat.
    def crearNuevoChat(self) -> None:
        # Obtenemos el ultimo chat y si este no tiene mensajes entonces lo mostramos.
        if self.chats:
            ultimoId, ultimoChat = next(reversed(self.chats.items()))
            if not ultimoChat.get("mensajes"):
                self.ubicadoEn = ultimoId
                self.chatSeleccionado = ultimoId
                self.recargarMensajes()
                self.poblarGridHistorial()
                self.actualizarVistaHistorial(False)
                return
        # Si no hay chats nuevos o vacios, entonces creamos uno nuevo.
        ids_numericos = [int(k) for k in self.chats if str(k).isdigit()]
        nuevo_id = str(max(ids_numericos, default=0) + 1)
        self.chats[nuevo_id] = {
            "id": nuevo_id,
            "titulo": f"Nuevo chat {nuevo_id}",
            "fecha_actualizacion": "Ahora",
            "mensajes": [],
        }
        self.ubicadoEn = nuevo_id
        self.chatSeleccionado = self.chats[nuevo_id]
        self.recargarMensajes()
        self.poblarGridHistorial()
        self.actualizarVistaHistorial(False)

    def recargarMensajes(self) -> None:
        while self.layoutMensajes.count():
            item = self.layoutMensajes.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()

        idChat = self.ubicadoEn
        chatActual = self.chats.get(str(idChat))
        if chatActual:
            self.lblTitCab.setText(f"JOI · {chatActual['titulo']}")
        else:
            self.lblTitCab.setText("Nombre IA >|< Chat de prueba")

        if idChat == 0 or not chatActual or not chatActual.get("mensajes"):
            self.layoutMensajes.addWidget(self.mensajeDefault())
            return

        for mensaje in chatActual["mensajes"]:
            self.layoutMensajes.addWidget(self.pintarMensaje(mensaje["texto"], mensaje["rol"]))

        self.layoutMensajes.addStretch()

    def cardMensajeODefault(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("vistaMensajes")
        self.layoutMensajes = QVBoxLayout(panel)
        self.layoutMensajes.setContentsMargins(4, 4, 4, 4)
        self.layoutMensajes.setSpacing(10)
        self.recargarMensajes()
        return panel


    # Si la lista esta vacia entonces mostrará un mensaje default de
    #no tienes mensaje realiza una pregunta o algo asi.
    def mensajeDefault(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("panelBienvenida")
        panelLayout = QVBoxLayout(panel)
        panelLayout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        panelLayout.setContentsMargins(0, 0, 0, 0)

        card = QWidget()
        card.setObjectName("cardBienvenida")
        card.setMaximumWidth(460)
        cardLayout = QVBoxLayout(card)
        cardLayout.setContentsMargins(24, 24, 24, 24)
        cardLayout.setSpacing(10)
        cardLayout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Contenedor del saludo
        contTitulo = QHBoxLayout()
        contTitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        contTitulo.setSpacing(8)

        icono = QSvgWidget(ruta_icono("saludo.svg"))
        icono.setFixedSize(28, 28)
        icono.setObjectName("icono")

        lblSaludo = QLabel("Bienvenido David")
        lblSaludo.setObjectName("lblSaludo")

        contTitulo.addWidget(icono)
        contTitulo.addWidget(lblSaludo)

        #Contenedor de subtitulo
        lblExplicacion = QLabel("Ingrese una pregunta para iniciar el chat o continue con algun chat pasado")
        lblExplicacion.setObjectName("lblExplicacion")
        lblExplicacion.setWordWrap(True)
        lblExplicacion.setAlignment(Qt.AlignmentFlag.AlignCenter)

        cardLayout.addLayout(contTitulo)
        cardLayout.addWidget(lblExplicacion)

        panelLayout.addStretch()
        panelLayout.addWidget(card, alignment=Qt.AlignmentFlag.AlignCenter)
        panelLayout.addStretch()
        return panel

    # Función que pinta en orden un mensaje.
    def pintarMensaje(self, mensaje: str, rol: str) -> QWidget:
        rol_limpio = rol.strip().lower()

        if rol_limpio == "ia":
            panel = self.mensajeIA(mensaje, "JOI")
            return panel

        panel = self.mensajeUsuario(mensaje)

        return panel

    def mensajeUsuario(self, mensaje: str)-> QWidget:
        panel = QWidget()
        panel.setObjectName("contMensaje")
        panel.setStyleSheet("""
        QWidget#contMensaje {
            background-color: transparent;
        }
        QLabel#BurbujaUsuario {
            background-color: #FFFFFF;
            color: #0B0C0E;
            border-radius: 14px;
            padding: 10px 14px;
            font-size: 13px;
            font-weight: 500;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        """)
        panelLayout = QHBoxLayout(panel)
        panelLayout.setContentsMargins(0, 2, 0, 2)

        lblMensaje = QLabel(mensaje)
        lblMensaje.setWordWrap(True)
        lblMensaje.setMaximumWidth(560)
        lblMensaje.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        lblMensaje.setObjectName("BurbujaUsuario")
        panelLayout.addStretch()
        panelLayout.addWidget(lblMensaje)
        return panel

    def mensajeIA(self, respuesta: str, nombreIA: str) -> QWidget:
        contFila = QWidget()
        contFila.setObjectName("contMensajeIA")
        filaLayout = QHBoxLayout(contFila)
        filaLayout.setContentsMargins(0, 2, 0, 2)

        panel = QWidget()
        panel.setObjectName("burbujaIA")
        panel.setMaximumWidth(620)
        panel.setStyleSheet("""
                    QWidget#burbujaIA {
                        background-color: rgba(20, 23, 28, 0.88);
                        border: 1px solid rgba(255, 255, 255, 0.15);
                        border-radius: 14px;
                    }
                    QLabel#nombreIA {
                        color: #7DD3FC;
                        background-color: transparent;
                        font-size: 11px;
                        font-weight: 600;
                        font-family: "Inter", "Segoe UI", sans-serif;
                    }
                    QLabel#textoIA {
                        color: #F4F6F8;
                        background-color: transparent;
                        font-size: 13px;
                        font-family: "Inter", "Segoe UI", sans-serif;
                    }
                """)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setContentsMargins(14, 10, 14, 12)
        panelLayout.setSpacing(4)

        lblRespuestaIA = QLabel(nombreIA)
        lblRespuestaIA.setObjectName("nombreIA")
        lblIaUser = QLabel(respuesta)
        lblIaUser.setObjectName("textoIA")
        lblIaUser.setWordWrap(True)
        lblIaUser.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)

        panelLayout.addWidget(lblRespuestaIA)
        panelLayout.addWidget(lblIaUser)

        filaLayout.addWidget(panel)
        filaLayout.addStretch()
        return contFila

    # Funcion que obtendra los chats de base de datos, por el momento son planos los datos.
    def obtenerChats(self) -> None:

        # chats_db = dict()
        chats_db = {
            "1": {
                "id": "5",
                "titulo": "Notas de refactor en cardChat",
                "fecha_actualizacion": "2026-12-14 22:10:00",
                "mensajes": [
                    {"id": 501, "rol": "Usuario", "texto": "Tengo un método a medias antes de panelScroll.", "orden": 1},
                    {"id": 502, "rol": "ia", "texto": "Completa o separa ese método y guarda la referencia al layout de mensajes para repintar limpio.", "orden": 2},
                    {"id": 503, "rol": "Usuario", "texto": "¿Cómo evito que se acumulen burbujas al cambiar de chat?", "orden": 3},
                    {"id": 504, "rol": "ia", "texto": "Limpia los widgets previos del layout antes de insertar los mensajes del chat elegido.", "orden": 4},
                ],
            },
            "2": {
                "id": "6",
                "titulo": "Prueba de mensajes largos",
                "fecha_actualizacion": "2026-12-15 23:00:00",
                "mensajes": [
                    {"id": 601,
                    "rol": "Usuario",
                     "texto": "Probando cómo se ve un chat con varias respuestas seguidas.",
                     "orden": 1},
                    {"id": 602,
                     "rol": "ia",
                     "texto": "Revisa márgenes, espaciado entre burbujas y comportamiento del scroll vertical.",
                     "orden": 2},
                    {"id": 603,
                     "rol": "Usuario",
                     "texto": "Listo, ya puedo iterar sobre mensajes para pintarlos.",
                     "orden": 3},
                    {"id": 604,
                     "rol": "ia",
                     "texto": "Recorre cada ítem según su rol y llama a mensajeUsuario o mensajeIA según corresponda.",
                     "orden": 4},
                    {"id": 605, "rol": "Usuario", "texto": "¿Qué pasa si el texto de la burbuja es muy largo o tiene varias líneas?", "orden": 5},
                    {"id": 606, "rol": "ia", "texto": "Con ajuste de línea activo crece hacia abajo y el scroll vertical te permite bajar sin deformar la tarjeta.", "orden": 6},

                ],
            },
        }
        self.chats = chats_db