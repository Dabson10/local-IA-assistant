import os
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QPixmap
from PyQt6.QtSvgWidgets import QSvgWidget
from ..paths import *
from PyQt6.QtWidgets import (
    QComboBox, QFileDialog, QGridLayout, QHBoxLayout, QLabel, QLineEdit,
    QPlainTextEdit, QPushButton, QScrollArea, QStackedWidget, QVBoxLayout,
    QWidget,
)


class PersonalidadView(QWidget):
    irAEntrenamiento = pyqtSignal()
    identidadAplicada = pyqtSignal(dict)

    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.setObjectName("areaPersonalidad")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.areaPersonalidad())


    # Contenedor para la sección Personalidad.
    def areaPersonalidad(self) -> QWidget:
        scroll = QScrollArea()
        scroll.setObjectName("scrollPersonalidad")
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
        QScrollArea#scrollPersonalidad {
            background-color: transparent;
            border: none;
        }
        QWidget#lienzoPersonalidad {
            background-color: transparent;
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

        # Panel en completo.
        panel = QWidget()
        panel.setObjectName("lienzoPersonalidad")
        # Creamos el layout del panel completo
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(0, 0, 4, 0)
        layout.setSpacing(14)
        # Creamos un layout para los contenedores horizontales.
        layoutH = QHBoxLayout()
        layoutH.setSpacing(14)
        layoutH.addWidget(self.identidadModeloView(), stretch=1)
        layoutH.addWidget(self.caracterComportamientoView(), stretch=1)


        # Agregamos la barra de Identidad y características + tarjetas + documentos.
        layout.addWidget(self.barraIdentidadView())
        layout.addLayout(layoutH)
        layout.addStretch()

        scroll.setWidget(panel)
        return scroll

    def barraIdentidadView(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("barraPersonalidad")
        panel.setStyleSheet("""
        QWidget#barraPersonalidad {
            background-color: rgba(20, 23, 28, 0.80);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 16px;
        }
        QLabel#lblSeccionPerso {
            background-color: transparent;
            color: #FFFFFF;
            font-size: 13px;
            font-weight: 600;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QLabel#lblEstadoPerso {
            background-color: rgba(255, 255, 255, 0.10);
            color: #6EE7B7;
            border-radius: 12px;
            padding: 4px 12px;
            font-size: 12px;
            font-weight: 500;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QLabel#lblEstadoPerso[estado="pendiente"] {
            color: #FCD34D;
        }
        QPushButton#restablecer {
            background-color: rgba(255, 255, 255, 0.05);
            color: #FFFFFF;
            border: 1px solid rgba(255, 255, 255, 0.20);
            border-radius: 14px;
            padding: 6px 14px;
            font-size: 12px;
            font-weight: 500;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QPushButton#restablecer:hover {
            background-color: rgba(255, 255, 255, 0.15);
        }
        QPushButton#restablecer:pressed {
            background-color: rgba(255, 255, 255, 0.22);
        }
        QPushButton#aplicar {
            background-color: #FFFFFF;
            color: #0B0C0E;
            border: none;
            border-radius: 14px;
            padding: 6px 16px;
            font-size: 12px;
            font-weight: 600;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QPushButton#aplicar:hover {
            background-color: #F4F6F8;
        }
        QPushButton#aplicar:pressed {
            background-color: #CFD7DC;
        }
        """)
        panelLayout = QHBoxLayout(panel)
        panelLayout.setContentsMargins(16, 10, 16, 10)
        panelLayout.setSpacing(10)

        lblSeccionPerso = QLabel("Identidad y características")
        lblSeccionPerso.setObjectName("lblSeccionPerso")

        self.lblEstadoPerso = QLabel("Sincronizado")
        self.lblEstadoPerso.setObjectName("lblEstadoPerso")
        self.lblEstadoPerso.setProperty("estado", "sincronizado")

        self.btnRestablecer = QPushButton("Restablecer")
        self.btnRestablecer.setObjectName("restablecer")
        self.btnRestablecer.clicked.connect(self.restablecerCampos)

        self.btnAplicar = QPushButton("Aplicar identidad y características")
        self.btnAplicar.setObjectName("aplicar")
        self.btnAplicar.clicked.connect(self.aplicarCambios)

        panelLayout.addWidget(lblSeccionPerso)
        panelLayout.addWidget(self.lblEstadoPerso)
        panelLayout.addStretch()
        panelLayout.addWidget(self.btnRestablecer)
        panelLayout.addWidget(self.btnAplicar)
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
            QPushButton#btnSubirSprite {
                background-color: transparent;
                color: #7DD3FC;
                border: none;
                padding: 2px 4px;
                font-size: 12px;
                font-weight: 500;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QPushButton#btnSubirSprite:hover {
                text-decoration: underline;
                color: #BAE6FD;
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
            QComboBox#combGenero,
            QComboBox#combTrato,
            QComboBox#combExtension {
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
            QComboBox#combGenero:on,
            QComboBox#combTrato:focus,
            QComboBox#combTrato:on,
            QComboBox#combExtension:focus,
            QComboBox#combExtension:on {
                border: 1px solid #7DD3FC;
            }
            QComboBox#combHablar::drop-down,
            QComboBox#combGenero::drop-down,
            QComboBox#combTrato::drop-down,
            QComboBox#combExtension::drop-down {
                border: none;
                width: 24px;
            }
            QComboBox#combHablar QAbstractItemView,
            QComboBox#combGenero QAbstractItemView,
            QComboBox#combTrato QAbstractItemView,
            QComboBox#combExtension QAbstractItemView {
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

        self.spriteSvg = QSvgWidget(ruta_icono("bot.svg"))
        self.spriteSvg.setObjectName("spriteIcon")
        self.spriteSvg.setFixedSize(56, 56)

        self.spriteImg = QLabel()
        self.spriteImg.setObjectName("spriteImg")
        self.spriteImg.setFixedSize(64, 64)
        self.spriteImg.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.spriteImg.hide()

        contSpriteLay.addWidget(self.spriteSvg, alignment=Qt.AlignmentFlag.AlignCenter)
        contSpriteLay.addWidget(self.spriteImg, alignment=Qt.AlignmentFlag.AlignCenter)

        btnSubirSprite = QPushButton("Subir sprite")
        btnSubirSprite.setObjectName("btnSubirSprite")
        btnSubirSprite.setCursor(Qt.CursorShape.PointingHandCursor)
        btnSubirSprite.clicked.connect(self.seleccionarSprite)

        contAspect.addWidget(contSprite, alignment=Qt.AlignmentFlag.AlignCenter)
        contAspect.addWidget(btnSubirSprite, alignment=Qt.AlignmentFlag.AlignCenter)

        # Ahora agregamos un contendor vertical para labels e inputs.
        contEstructura = QVBoxLayout()
        contEstructura.setSpacing(10)
        lbNombre = QLabel("Nombre de la IA")
        lbNombre.setObjectName("lblCampo")
        self.inNombre = QLineEdit()
        self.inNombre.setObjectName("inNombre")
        self.inNombre.setPlaceholderText("Ej. JOI")
        self.inNombre.textChanged.connect(self.marcarCambiosSinAplicar)

        # Combos horizontales fila 1.
        contComboH = QHBoxLayout()
        contComboH.setSpacing(12)
        # Combo y label junto.
        contComLabel1 = QVBoxLayout()
        contComLabel1.setSpacing(4)
        contComLabel2 = QVBoxLayout()
        contComLabel2.setSpacing(4)
        lbHablar = QLabel("Forma de hablar")
        lbHablar.setObjectName("lblCampo")
        self.combHablar = QComboBox()
        self.combHablar.setObjectName("combHablar")
        self.combHablar.addItems(["Sin edad definida", "Joven y energética",
                                  "Adulta y serena", "Veterana y sabia"])
        self.combHablar.currentIndexChanged.connect(self.marcarCambiosSinAplicar)

        lbGenero = QLabel("Género")
        lbGenero.setObjectName("lblCampo")
        self.combGenero = QComboBox()
        self.combGenero.setObjectName("combGenero")
        self.combGenero.addItems(["Hombre", "Mujer", "Sin especificar"])
        self.combGenero.currentIndexChanged.connect(self.marcarCambiosSinAplicar)

        contComLabel1.addWidget(lbHablar)
        contComLabel1.addWidget(self.combHablar)
        contComLabel2.addWidget(lbGenero)
        contComLabel2.addWidget(self.combGenero)
        # Lo guardamos en el horizontal.
        contComboH.addLayout(contComLabel1)
        contComboH.addLayout(contComLabel2)

        # Combos horizontales fila 2 (Trato y Extensión).
        contComboH2 = QHBoxLayout()
        contComboH2.setSpacing(12)
        contComLabel3 = QVBoxLayout()
        contComLabel3.setSpacing(4)
        contComLabel4 = QVBoxLayout()
        contComLabel4.setSpacing(4)

        lbTrato = QLabel("Trato")
        lbTrato.setObjectName("lblCampo")
        self.combTrato = QComboBox()
        self.combTrato.setObjectName("combTrato")
        self.combTrato.addItems(["Tú", "Usted", "Neutro / Técnico"])
        self.combTrato.currentIndexChanged.connect(self.marcarCambiosSinAplicar)

        lbExtension = QLabel("Extensión")
        lbExtension.setObjectName("lblCampo")
        self.combExtension = QComboBox()
        self.combExtension.setObjectName("combExtension")
        self.combExtension.addItems(["Breve", "Equilibrada", "Detallada"])
        self.combExtension.setCurrentIndex(1)
        self.combExtension.currentIndexChanged.connect(self.marcarCambiosSinAplicar)

        contComLabel3.addWidget(lbTrato)
        contComLabel3.addWidget(self.combTrato)
        contComLabel4.addWidget(lbExtension)
        contComLabel4.addWidget(self.combExtension)
        contComboH2.addLayout(contComLabel3)
        contComboH2.addLayout(contComLabel4)

        # Ahora en el panel inicial guardamos lo obtenido.
        contEstructura.addWidget(lbNombre)
        contEstructura.addWidget(self.inNombre)
        contEstructura.addLayout(contComboH)
        contEstructura.addLayout(contComboH2)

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
            QWidget#contArchivoPersona {
                background-color: rgba(27, 32, 36, 0.80);
                border: 1px dashed rgba(255, 255, 255, 0.30);
                border-radius: 10px;
            }
            QLabel#lblArchivoRol {
                background-color: transparent;
                color: #FFFFFF;
                font-size: 12px;
                font-weight: 600;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QLabel#lblArchivoRolSub {
                background-color: transparent;
                color: #CFD7DC;
                font-size: 11px;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QPushButton#btnSubirRol {
                background-color: #FFFFFF;
                color: #0B0C0E;
                border: none;
                border-radius: 12px;
                padding: 5px 12px;
                font-size: 12px;
                font-weight: 600;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QPushButton#btnSubirRol:hover {
                background-color: #F4F6F8;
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
        contBotones.addWidget(self.btnTexto)

        # Agregamos en la cabcera los respectivos contenedores.
        cabecera.addLayout(contTitle)
        cabecera.addStretch()
        cabecera.addWidget(contToggle)

        # Contenedor para las cajas de texto
        contCajas = QVBoxLayout()
        contCajas.setSpacing(8)
        lbCaracter = QLabel("Reglas de carácter")
        lbCaracter.setObjectName("lblCampo")

        self.stackModoCaracter = QStackedWidget()
        self.stackModoCaracter.setMaximumHeight(82)

        self.boxCaracter = QPlainTextEdit()
        self.boxCaracter.setObjectName("boxCaracter")
        self.boxCaracter.setPlaceholderText("Ingrese caracteristicas de caracter.")
        self.boxCaracter.setMaximumHeight(80)
        self.boxCaracter.textChanged.connect(self.marcarCambiosSinAplicar)

        contArchivoPersona = QWidget()
        contArchivoPersona.setObjectName("contArchivoPersona")
        archivoLayout = QHBoxLayout(contArchivoPersona)
        archivoLayout.setContentsMargins(12, 10, 12, 10)
        archivoLayout.setSpacing(10)


        archivoLayout.addStretch()

        self.stackModoCaracter.addWidget(self.boxCaracter)
        self.stackModoCaracter.addWidget(contArchivoPersona)
        self.stackModoCaracter.setCurrentIndex(0)

        # Aqui podrias agregar la linea media, pero eso arreglalo despues.
        lbComportamiento = QLabel("Reglas de comportamiento")
        lbComportamiento.setObjectName("lblCampo")
        self.boxComportamiento = QPlainTextEdit()
        self.boxComportamiento.setObjectName("boxComportamiento")
        self.boxComportamiento.setPlaceholderText("Ingrese caracteristicas de comportamiento.")
        self.boxComportamiento.setMaximumHeight(80)
        self.boxComportamiento.textChanged.connect(self.marcarCambiosSinAplicar)

        lbMasInfo = QLabel("Si falta información")
        lbMasInfo.setObjectName("lblCampo")
        self.comboMasInfo = QComboBox()
        self.comboMasInfo.setObjectName("comboMasInfo")
        self.comboMasInfo.setPlaceholderText("Caracteristicas extras.")
        self.comboMasInfo.addItems(["Idicar que no esta en los documentos.",
                                    "Pedir aclaración.",
                                    "Complementar con conocimiento general."])
        self.comboMasInfo.currentIndexChanged.connect(self.marcarCambiosSinAplicar)

        contCajas.addWidget(lbCaracter)
        contCajas.addWidget(self.stackModoCaracter)
        contCajas.addWidget(lbComportamiento)
        contCajas.addWidget(self.boxComportamiento)
        contCajas.addWidget(lbMasInfo)
        contCajas.addWidget(self.comboMasInfo)

        # Ahora al panel agregamos los otros layouts
        panelLayout.addLayout(cabecera)
        panelLayout.addLayout(contCajas)

        return panel

    def seleccionarSprite(self) -> None:
        ruta_inicial = os.path.abspath(os.path.expanduser("~/Pictures"))
        archivo, _ = QFileDialog.getOpenFileName(
            self,
            "Seleccionar sprite",
            ruta_inicial,
            "Imágenes (*.png *.jpg *.jpeg *.webp *.svg)",
        )
        if not archivo:
            return
        if archivo.lower().endswith(".svg"):
            self.spriteImg.hide()
            self.spriteSvg.load(archivo)
            self.spriteSvg.show()
        else:
            pixmap = QPixmap(archivo).scaled(
                64, 64, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation
            )
            if not pixmap.isNull():
                self.spriteSvg.hide()
                self.spriteImg.setPixmap(pixmap)
                self.spriteImg.show()
        self.marcarCambiosSinAplicar()

    def marcarCambiosSinAplicar(self) -> None:
        self.lblEstadoPerso.setText("Cambios sin aplicar")
        self.lblEstadoPerso.setProperty("estado", "pendiente")
        self.lblEstadoPerso.style().unpolish(self.lblEstadoPerso)
        self.lblEstadoPerso.style().polish(self.lblEstadoPerso)

    def aplicarCambios(self) -> None:
        datos = {
            "nombre": self.inNombre.text().strip() or "JOI",
            "forma_hablar": self.combHablar.currentText(),
            "genero": self.combGenero.currentText(),
            "trato": self.combTrato.currentText(),
            "extension": self.combExtension.currentText(),
            "caracter": self.boxCaracter.toPlainText().strip(),
            "comportamiento": self.boxComportamiento.toPlainText().strip(),
            "falta_info": self.comboMasInfo.currentText(),
        }
        self.lblEstadoPerso.setText("Sincronizado")
        self.lblEstadoPerso.setProperty("estado", "sincronizado")
        self.lblEstadoPerso.style().unpolish(self.lblEstadoPerso)
        self.lblEstadoPerso.style().polish(self.lblEstadoPerso)
        self.identidadAplicada.emit(datos)

    def restablecerCampos(self) -> None:
        self.inNombre.clear()
        self.combHablar.setCurrentIndex(0)
        self.combGenero.setCurrentIndex(0)
        self.combTrato.setCurrentIndex(0)
        self.combExtension.setCurrentIndex(1)
        self.boxCaracter.clear()
        self.boxComportamiento.clear()
        self.comboMasInfo.setCurrentIndex(0)
        self.spriteImg.hide()
        self.spriteSvg.load(ruta_icono("bot.svg"))
        self.spriteSvg.show()
        self.lblEstadoPerso.setText("Sincronizado")
        self.lblEstadoPerso.setProperty("estado", "sincronizado")
        self.lblEstadoPerso.style().unpolish(self.lblEstadoPerso)
        self.lblEstadoPerso.style().polish(self.lblEstadoPerso)

    def seleccionarArchivoRol(self) -> None:
        ruta_inicial = os.path.abspath(os.path.expanduser("~/Documents"))
        archivo, _ = QFileDialog.getOpenFileName(
            self,
            "Seleccionar archivo de rol",
            ruta_inicial,
            "Documentos de texto (*.txt *.md);;Todos los archivos (*)",
        )
        if archivo:
            self.lblArchivoRol.setText(os.path.basename(archivo))
            self.lblArchivoRolSub.setText("Archivo activo · UTF-8")

