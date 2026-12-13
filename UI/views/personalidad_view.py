from PyQt6.QtCore import Qt
from PyQt6.QtSvgWidgets import QSvgWidget
from ..paths import *
from PyQt6.QtWidgets import (
    QComboBox, QHBoxLayout, QLabel, QLineEdit,
    QPlainTextEdit, QPushButton, QVBoxLayout,
    QWidget,
)


class PersonalidadView(QWidget):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.setObjectName("areaPersonalidad")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.areaPersonalidad())


    # Contenedor para la sección Personalidad.
    def areaPersonalidad(self) -> QWidget:
        # Panel en completo.
        panel = QWidget()
        panel.setObjectName("areaPersonalidad")
        panel.setStyleSheet(f"""
        QWidget#areaPersonalidad {{}}
        """)
        # Creamos el layout del panel completo
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(0, 0, 0, 0)
        # Creamos un layout para los contenedores horizontales.
        layoutH = QHBoxLayout()
        layoutH.addWidget(self.identidadModeloView())
        layoutH.addWidget(self.caracterComportamientoView())


        # Agregamos los otros layout al layout principal.
        layout.addLayout(layoutH)
        layout.addStretch()
        return panel
    # Tarjeta para la Identidad del modelo.(cont izquierdo)
    def identidadModeloView(self) -> QWidget:
        # Creo el panel de la seccion identidad.
        panel = QWidget()
        panel.setObjectName("identidadModeloView")
        panel.setContentsMargins(20, 15, 20, 15)
        panel.setStyleSheet("""
            QWidget#identidadModeloView {
                background-color: rgba(38, 46, 51, 0.75);
                border: 1px solid rgba(255, 255, 255, 0.15);
                border-radius: 16px;
            }
            QLabel#tituloTarjeta {
                background-color: transparent;
                color: #FFFFFF;
                font-size: 17px;
                font-weight: 600;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QLabel#subtituloTarjeta {
                background-color: transparent;
                color: #CFD7DC;
                font-size: 12px;
                font-weight: 400;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QWidget#contSprite {
                background-color: rgba(20, 23, 28, 0.90);
                border: 1px solid rgba(255, 255, 255, 0.20);
                border-radius: 16px;
            }
            QLabel#lblSubir {
                background-color: transparent;
                color: #7DD3FC;
                font-size: 12px;
                font-weight: 500;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QLabel#lblCampo {
                background-color: transparent;
                color: #CFD7DC;
                font-size: 12px;
                font-weight: 500;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QLineEdit#inNombre {
                background-color: rgba(27, 32, 36, 0.90);
                color: #FFFFFF;
                border: 1px solid rgba(255, 255, 255, 0.20);
                border-radius: 10px;
                padding: 8px 12px;
                font-size: 14px;
                font-weight: 600;
                font-family: "Inter", "Segoe UI", sans-serif;
                selection-background-color: #7DD3FC;
                selection-color: #0B0C0E;
            }
            QLineEdit#inNombre:focus {
                border: 1px solid #7DD3FC;
            }
            QComboBox#combHablar,
            QComboBox#combGenero {
                background-color: rgba(27, 32, 36, 0.90);
                color: #FFFFFF;
                border: 1px solid rgba(255, 255, 255, 0.20);
                border-radius: 10px;
                padding: 7px 12px;
                font-size: 13px;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QComboBox#combHablar:focus,
            QComboBox#combHablar:on,
            QComboBox#combGenero:focus,
            QComboBox#combGenero:on {
                border: 1px solid #7DD3FC;
            }
            QComboBox#combHablar::drop-down,
            QComboBox#combGenero::drop-down {
                border: none;
                width: 24px;
            }
            QComboBox#combHablar QAbstractItemView,
            QComboBox#combGenero QAbstractItemView {
                background-color: #14171C;
                color: #F4F6F8;
                border: 1px solid rgba(255, 255, 255, 0.20);
                border-radius: 10px;
                selection-background-color: #7DD3FC;
                selection-color: #0B0C0E;
                outline: 0;
            }
        """)
        # Layout para pintar el diseño del panel.
        panelLayout = QVBoxLayout(panel)
        panelLayout.setSpacing(16)
        # ==================CABECERA====================
        # Contenedor de la cabecera.
        contCabecera = QHBoxLayout()
        # Contenedor para titulos en la cabecera.
        contTile = QVBoxLayout()
        contTile.setSpacing(2)
        titulo = QLabel("Identidad del Modelo")
        titulo.setObjectName("tituloTarjeta")
        subtitulo = QLabel("Nombre, sprite y estilo de respuesta")
        subtitulo.setObjectName("subtituloTarjeta")
        contTile.addWidget(titulo) #Asignamos.
        contTile.addWidget(subtitulo)


        # Ahora a la cabecera agregamos la columna con titulo y subtitulo, junto con el otro contenedor
        # de botones.
        contCabecera.addLayout(contTile)
        contCabecera.addStretch()

        #Contenedor horizontal para el sprite y los inputs.
        contHAspInp = QHBoxLayout()
        contHAspInp.setSpacing(20)
        contHAspInp.setAlignment(Qt.AlignmentFlag.AlignTop)

        #Agregamos el contenedor para el sprite o imagen de la IA.
        contAspect = QVBoxLayout()
        contAspect.setSpacing(6)
        contAspect.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)

        # Caja cuadrada contenedora para centrar el icono del sprite.
        contSprite = QWidget()
        contSprite.setObjectName("contSprite")
        contSprite.setFixedSize(96, 96)
        contSpriteLay = QVBoxLayout(contSprite)
        contSpriteLay.setContentsMargins(0, 0, 0, 0)
        contSpriteLay.setAlignment(Qt.AlignmentFlag.AlignCenter)

        sprite = QSvgWidget(ruta_icono("bot.svg"))
        sprite.setObjectName("spriteIcon")
        sprite.setFixedSize(56, 56)
        contSpriteLay.addWidget(sprite, alignment=Qt.AlignmentFlag.AlignCenter)

        lblSubir = QLabel("Subir sprite")
        lblSubir.setObjectName("lblSubir")
        lblSubir.setAlignment(Qt.AlignmentFlag.AlignCenter)

        contAspect.addWidget(contSprite, alignment=Qt.AlignmentFlag.AlignCenter)
        contAspect.addWidget(lblSubir, alignment=Qt.AlignmentFlag.AlignCenter)

        # Ahora agregamos un contendor vertical para labels e inputs.
        contEstructura = QVBoxLayout()
        contEstructura.setSpacing(10)
        lbNombre = QLabel("Nombre de la IA")
        lbNombre.setObjectName("lblCampo")
        inNombre = QLineEdit()
        inNombre.setObjectName("inNombre")
        inNombre.setPlaceholderText("Ej. JOI")

        # Combos horizontales.
        contComboH = QHBoxLayout()
        contComboH.setSpacing(12)
        # Combo y label junto.
        contComLabel1 = QVBoxLayout()
        contComLabel1.setSpacing(4)
        contComLabel2 = QVBoxLayout()
        contComLabel2.setSpacing(4)
        lbHablar = QLabel("Forma de hablar")
        lbHablar.setObjectName("lblCampo")
        combHablar = QComboBox()
        combHablar.setObjectName("combHablar")
        combHablar.addItems(["Sin edad definida", "Joven y energética",
                             "Adulta y serena", "Veterana y sabia"])
        lbGenero = QLabel("Género")
        lbGenero.setObjectName("lblCampo")
        combGenero = QComboBox()
        combGenero.setObjectName("combGenero")
        combGenero.addItems(["Hombre", "Mujer", "Sin especificar"])
        contComLabel1.addWidget(lbHablar)
        contComLabel1.addWidget(combHablar)
        contComLabel2.addWidget(lbGenero)
        contComLabel2.addWidget(combGenero)
        # Lo guardamos en el horizontal.
        contComboH.addLayout(contComLabel1)
        contComboH.addLayout(contComLabel2)


        # Ahora en el panel inicial guardamos lo obtenido.
        contEstructura.addWidget(lbNombre)
        contEstructura.addWidget(inNombre)
        contEstructura.addLayout(contComboH)

        #Guardamos contEstructura y el del sprite en el layout horizontal
        contHAspInp.addLayout(contAspect)
        contHAspInp.addLayout(contEstructura)

        # Agregamos los layouts extra a el panel principal.
        panelLayout.addLayout(contCabecera)
        panelLayout.addLayout(contHAspInp)
        panelLayout.addStretch()
        return panel
    # Tarjeta para el comportamiento (Con derecho).
    def caracterComportamientoView(self) -> QWidget:
        panel = QWidget()
        panel.setContentsMargins(20, 15, 20, 15)
        panel.setObjectName("caracterComportamientoView")
        panel.setStyleSheet("""
            QWidget#caracterComportamientoView {
                background-color: rgba(38, 46, 51, 0.75);
                border: 1px solid rgba(255, 255, 255, 0.15);
                border-radius: 16px;
            }
            QLabel#tituloTarjeta {
                background-color: transparent;
                color: #FFFFFF;
                font-size: 17px;
                font-weight: 600;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QLabel#subtituloTarjeta {
                background-color: transparent;
                color: #CFD7DC;
                font-size: 12px;
                font-weight: 400;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QLabel#lblCampo {
                background-color: transparent;
                color: #CFD7DC;
                font-size: 12px;
                font-weight: 500;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QPlainTextEdit#boxCaracter,
            QPlainTextEdit#boxComportamiento {
                background-color: rgba(27, 32, 36, 0.90);
                color: #FFFFFF;
                border: 1px solid rgba(255, 255, 255, 0.20);
                border-radius: 10px;
                padding: 8px 12px;
                font-size: 12px;
                font-family: "Inter", "Segoe UI", sans-serif;
                selection-background-color: #7DD3FC;
                selection-color: #0B0C0E;
            }
            QPlainTextEdit#boxCaracter:focus,
            QPlainTextEdit#boxComportamiento:focus {
                border: 1px solid #7DD3FC;
            }
            QComboBox#comboMasInfo {
                background-color: rgba(27, 32, 36, 0.90);
                color: #FFFFFF;
                border: 1px solid rgba(255, 255, 255, 0.20);
                border-radius: 10px;
                padding: 7px 12px;
                font-size: 12px;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QComboBox#comboMasInfo:focus,
            QComboBox#comboMasInfo:on {
                border: 1px solid #7DD3FC;
            }
            QComboBox#comboMasInfo::drop-down {
                border: none;
                width: 24px;
            }
            QComboBox#comboMasInfo QAbstractItemView {
                background-color: #14171C;
                color: #F4F6F8;
                border: 1px solid rgba(255, 255, 255, 0.20);
                border-radius: 10px;
                selection-background-color: #7DD3FC;
                selection-color: #0B0C0E;
                outline: 0;
            }
            QWidget#contToggle {
                background-color: rgba(20, 23, 28, 0.80);
                border: 1px solid rgba(255, 255, 255, 0.15);
                border-radius: 16px;
            }
            QPushButton#btnTexto,
            QPushButton#btnArchivo {
                background-color: transparent;
                color: #CFD7DC;
                border: none;
                border-radius: 12px;
                padding: 4px 12px;
                font-size: 12px;
                font-weight: 500;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QPushButton#btnTexto:hover,
            QPushButton#btnArchivo:hover {
                background-color: rgba(255, 255, 255, 0.08);
                color: #FFFFFF;
            }
            QPushButton#btnTexto[activo="true"],
            QPushButton#btnArchivo[activo="true"] {
                background-color: #FFFFFF;
                color: #0B0C0E;
                font-weight: 600;
            }
        """)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setSpacing(12)

        # Contenedor de la cabera
        cabecera = QHBoxLayout()

        # Contenedor para titulo y subtitulo.
        contTitle = QVBoxLayout()
        contTitle.setSpacing(2)
        title = QLabel("Carácter y Comportamiento")
        title.setObjectName("tituloTarjeta")
        subTitle = QLabel("Texto plano o documento de rol")
        subTitle.setObjectName("subtituloTarjeta")
        contTitle.addWidget(title)
        contTitle.addWidget(subTitle)

        # Contenedor pill para los botones de modo.
        contToggle = QWidget()
        contToggle.setObjectName("contToggle")
        contBotones = QHBoxLayout(contToggle)
        contBotones.setContentsMargins(4, 4, 4, 4)
        contBotones.setSpacing(4)
        self.btnTexto = QPushButton("Texto")
        self.btnTexto.setObjectName("btnTexto")
        self.btnTexto.setProperty("activo", True)
        self.btnArchivo = QPushButton("Archivo")
        self.btnArchivo.setObjectName("btnArchivo")
        self.btnArchivo.setProperty("activo", False)
        contBotones.addWidget(self.btnTexto)
        contBotones.addWidget(self.btnArchivo)

        # Agregamos en la cabcera los respectivos contenedores.
        cabecera.addLayout(contTitle)
        cabecera.addStretch()
        cabecera.addWidget(contToggle)

        # Contenedor para las cajas de texto
        contCajas = QVBoxLayout()
        contCajas.setSpacing(8)
        lbCaracter = QLabel("Reglas de carácter")
        lbCaracter.setObjectName("lblCampo")
        boxCaracter = QPlainTextEdit()
        boxCaracter.setObjectName("boxCaracter")
        boxCaracter.setPlaceholderText("Ingrese caracteristicas de caracter.")
        boxCaracter.setMaximumHeight(80)
        # Aqui podrias agregar la linea media, pero eso arreglalo despues.
        lbComportamiento = QLabel("Reglas de comportamiento")
        lbComportamiento.setObjectName("lblCampo")
        boxComportamiento = QPlainTextEdit()
        boxComportamiento.setObjectName("boxComportamiento")
        boxComportamiento.setPlaceholderText("Ingrese caracteristicas de comportamiento.")
        boxComportamiento.setMaximumHeight(80)

        lbMasInfo = QLabel("Si falta información")
        lbMasInfo.setObjectName("lblCampo")
        comboMasInfo = QComboBox()
        comboMasInfo.setObjectName("comboMasInfo")
        comboMasInfo.setPlaceholderText("Caracteristicas extras.")
        comboMasInfo.addItems(["Idicar que no esta en los documentos.",
                               "Pedir aclaración.",
                               "Complementar con conocimiento general."])

        contCajas.addWidget(lbCaracter)
        contCajas.addWidget(boxCaracter)
        contCajas.addWidget(lbComportamiento)
        contCajas.addWidget(boxComportamiento)
        contCajas.addWidget(lbMasInfo)
        contCajas.addWidget(comboMasInfo)

        # Ahora al panel agregamos los otros layouts
        panelLayout.addLayout(cabecera)
        panelLayout.addLayout(contCajas)

        return panel
