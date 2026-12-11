import sys
from fondo_widget import ContenedorPrincipal
from operator import contains
from pathlib import Path
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon
from PyQt6.QtSvgWidgets import QSvgWidget
from PyQt6.QtGui import QFontDatabase
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QPushButton,
                             QVBoxLayout, QLabel, QInputDialog, QLineEdit,
                             QComboBox, QHBoxLayout, QPlainTextEdit)


class VentanaPrincipal(QMainWindow):

    def __init__(self):
        super().__init__()
        self.iniciarVentana()
        self.setCentralWidget(self.contenedorGeneral())

    def iniciarVentana(self) -> None:
        self.setWindowTitle("Asistente local")
        self.resize(1024, 700)
        self.setMinimumSize(900, 680)
    #     Esta funcion contendra todos los contenedores por separado o agrupados.
    def contenedorGeneral(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("contenedorGeneral")
        panel.setStyleSheet("""
        QWidget#contenedorGeneral {
            background-color: #0B0C0E;
        }
        QWidget#panelIzquierdo {
            background-color: transparent;
            border: none;
        }
        QWidget#panelIzquierdo QPushButton {
            background-color: transparent;
            border: none;
            border-radius: 18px;
        }
        QWidget#panelIzquierdo QPushButton:hover {
            background-color: rgba(255, 255, 255, 0.10);
        }
        QWidget#panelIzquierdo QPushButton[activo="true"] {
            background-color: rgba(255, 255, 255, 0.18);
            border: 1px solid rgba(255, 255, 255, 0.28);
        }
        """)
        panelLayout = QVBoxLayout(panel)
        # Creamos un layout horizontal para meter la barra lateral y el contenedor principal.
        panelH = QHBoxLayout()
        panelH.addWidget(self.barraLateral())
        panelH.addWidget(self.contenedorPrincipal())
        # Guardamos los layouts y widgets en el panel principal.
        panelLayout.addLayout(panelH)
        panelLayout.addWidget(self.piePagina())

        return panel

    # Barra lateral izquierda.
    def barraLateral(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("panelIzquierdo")
        # border-right: 1px solid rgba(239, 242, 234, 0.14);
        panel.setStyleSheet("""
        QWidget#panelIzquierdo {
            background-color: transparent;
            border: none;
        }

        QWidget#panelIzquierdo QPushButton {
            background-color: transparent;
            border: none;
            border-radius: 18px;
        }

        QWidget#panelIzquierdo QPushButton:hover {
            background-color: rgba(255, 255, 255, 0.10);
        }

        QWidget#panelIzquierdo QPushButton:pressed {
            background-color: rgba(255, 255, 255, 0.18);
        }

        QWidget#panelIzquierdo QPushButton[activo="true"] {
            background-color: rgba(255, 255, 255, 0.18);
            border: 1px solid rgba(255, 255, 255, 0.28);
            border-radius: 18px;
        }
        """)
        panel.setFixedWidth(56)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setContentsMargins(0, 12, 0, 12)
        panelLayout.setSpacing(14)
        panelLayout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        icon = QSvgWidget("../assets/icons/terminal.svg")
        icon.setObjectName("iconoMarca")
        icon.setFixedSize(30, 30)
        # Boton para la seccion de identidad
        btnIdentidad = QPushButton()
        btnIdentidad.setObjectName("btnIdentidad")
        btnIdentidad.setIcon(QIcon("../assets/icons/bot.svg"))
        btnIdentidad.setIconSize(QSize(25, 25))
        btnIdentidad.setFixedSize(36, 36)
        # Boton para la seccion de entrenamiento.
        btnEntrenar = QPushButton()
        btnEntrenar.setObjectName("btnEntrenar")
        btnEntrenar.setIcon(QIcon("../assets/icons/database.svg"))
        btnEntrenar.setIconSize(QSize(25, 25))
        btnEntrenar.setFixedSize(36, 36)
        # Boton para la seccion de chat
        btnChat = QPushButton()
        btnChat.setObjectName("btnChat")
        btnChat.setIcon(QIcon("../assets/icons/message.svg"))
        btnChat.setIconSize(QSize(25, 25))
        btnChat.setFixedSize(36, 36)
        # Boton para la seccion de descargas.
        btnDown = QPushButton()
        btnDown.setObjectName("btnDown")
        btnDown.setIcon(QIcon("../assets/icons/download.svg"))
        btnDown.setIconSize(QSize(25, 25))
        btnDown.setFixedSize(36, 36)

        panelLayout.addWidget(icon, alignment=Qt.AlignmentFlag.AlignCenter)
        panelLayout.addStretch()
        panelLayout.addWidget(btnIdentidad, alignment=Qt.AlignmentFlag.AlignCenter)
        panelLayout.addWidget(btnEntrenar, alignment=Qt.AlignmentFlag.AlignCenter)
        panelLayout.addWidget(btnChat, alignment=Qt.AlignmentFlag.AlignCenter)
        panelLayout.addStretch(115)# Preguntar.
        panelLayout.addWidget(btnDown, alignment=Qt.AlignmentFlag.AlignCenter)
        return panel



    def contenedorPrincipal(self) -> QWidget:
        #Se crea el espacio o en este caso el contenedor de los componentes.
        contenedor = ContenedorPrincipal("../assets/image/fondo.jpg", radio=24)

        contenedor.setObjectName("contenedorPrincipal")
        # Estilos del contenedor principal o de la ventana en general.
        contenedor.setStyleSheet("""
                QWidget#contenedorPrincipal {
                    background-color: transparent;
                    color: #F4F6F8;
                    border: 1px solid rgba(255, 255, 255, 0.15);
                    border-radius: 24px;
                }
                QWidget#contenedorPrincipal QLabel {
                    background-color: transparent;
                    color: #F4F6F8;
                    font-family: "Inter", "Segoe UI", sans-serif;
                }
            """)
        # Se crea un layout, esquema en el que vendra la info de los componentes.
        # Y le decimos en donde empezará, osea el contenedor.
        layout = QVBoxLayout(contenedor)
        # Le agregamos un margen a la interfaz.
        layout.setContentsMargins(20,10,20,0)
        # Un espaciado.
        layout.setSpacing(12)

        cabeceraCont = self.cabecera()
        # contenedorBajo = self.areaPersonalidad()
        # contenedorBajo = self.areaEntrenamiento()
        contenedorBajo = self.areaDescarga()
        # contenedorBajo = self.areaPersonalidad()


        layout.addWidget(cabeceraCont)
        layout.addWidget(contenedorBajo)
        return contenedor


    # Cabecera de la app.
    def cabecera(self) -> QWidget :
        fuente = self.registrarFuente("../assets/fonts/Basteleur-Bold.ttf", fallback="Consolas")
        panel = QWidget()
        panel.setObjectName("cabecera")
        panel.setFixedHeight(64)
        panel.setContentsMargins(20, 10, 20, 10)

        panel.setStyleSheet(f"""
                QWidget#cabecera {{
                    background-color: rgba(20, 23, 28, 0.85);
                    border: 1px solid rgba(255, 255, 255, 0.15);
                    border-radius: 16px;
                }}
                QLabel#lblEstado {{
                    background-color: rgba(255, 255, 255, 0.10);
                    color: #6EE7B7;
                    border-radius: 12px;
                    padding: 5px 12px;
                    font-size: 12px;
                    font-weight: 500;
                    font-family: "Inter", "Segoe UI", sans-serif;
                }}
                QLabel#titulo {{
                    color: #FFFFFF;
                    font-size: 22px;
                    font-weight: 600;
                    font-family: "Inter", "Segoe UI", sans-serif;
                    background-color: transparent;
                    padding: 0px;
                }}
                QPushButton#restablecer {{
                    background-color: rgba(255, 255, 255, 0.05);
                    color: #FFFFFF;
                    border: 1px solid rgba(255, 255, 255, 0.20);
                    border-radius: 14px;
                    padding: 6px 14px;
                    font-size: 12px;
                    font-weight: 500;
                    font-family: "Inter", "Segoe UI", sans-serif;
                }}
                QPushButton#restablecer:hover {{
                    background-color: rgba(255, 255, 255, 0.15);
                }}
                QPushButton#restablecer:pressed {{
                    background-color: rgba(255, 255, 255, 0.22);
                }}
                QPushButton#aplicar {{
                    background-color: #FFFFFF;
                    color: #0B0C0E;
                    border: none;
                    border-radius: 14px;
                    padding: 6px 16px;
                    font-size: 12px;
                    font-weight: 600;
                    font-family: "Inter", "Segoe UI", sans-serif;
                }}
                QPushButton#aplicar:hover {{
                    background-color: #F4F6F8;
                }}
                QPushButton#aplicar:pressed {{
                    background-color: #CFD7DC;
                }}
            """)

        layout = QHBoxLayout(panel)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)
        titulo = QLabel("Ayudante Local :3")
        titulo.setObjectName("titulo")


        #Subcontenedor con botones.
        # contBotones.setFixedHeight(40)
        subLayout = QHBoxLayout()
        subLayout.setObjectName("contBotones")
        subLayout.setContentsMargins(10, 0, 0, 0)
        subLayout.setSpacing(10)
        # Creamos los componentes.
        lblEstado = QLabel("Sincronizado")
        lblEstado.setObjectName("lblEstado")
        self.btnRestablecer = QPushButton("Restablecer")
        self.btnRestablecer.setObjectName("restablecer")
        self.btnAplicar = QPushButton("Aplicar")
        self.btnAplicar.setObjectName("aplicar")


        # Pintamos los componentes en el subcontenedor.
        subLayout.addWidget(lblEstado)
        subLayout.addWidget(self.btnRestablecer, stretch=1)
        subLayout.addWidget(self.btnAplicar, stretch=1)

        # Plasmamos los componentes en el contenedor principal.
        layout.addWidget(titulo)
        layout.addStretch()
        layout.addLayout(subLayout)

        return panel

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
            QLineEdit {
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
            QLineEdit:focus {
                border: 1px solid #7DD3FC;
            }
            QComboBox {
                background-color: rgba(27, 32, 36, 0.90);
                color: #FFFFFF;
                border: 1px solid rgba(255, 255, 255, 0.20);
                border-radius: 10px;
                padding: 7px 12px;
                font-size: 13px;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QComboBox:focus, QComboBox:on {
                border: 1px solid #7DD3FC;
            }
            QComboBox::drop-down {
                border: none;
                width: 24px;
            }
            QComboBox QAbstractItemView {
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

        sprite = QSvgWidget("../assets/icons/bot.svg")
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
            QPlainTextEdit {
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
            QPlainTextEdit:focus {
                border: 1px solid #7DD3FC;
            }
            QComboBox {
                background-color: rgba(27, 32, 36, 0.90);
                color: #FFFFFF;
                border: 1px solid rgba(255, 255, 255, 0.20);
                border-radius: 10px;
                padding: 7px 12px;
                font-size: 12px;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QComboBox:focus, QComboBox:on {
                border: 1px solid #7DD3FC;
            }
            QComboBox::drop-down {
                border: none;
                width: 24px;
            }
            QComboBox QAbstractItemView {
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
            QWidget#contToggle QPushButton {
                background-color: transparent;
                color: #CFD7DC;
                border: none;
                border-radius: 12px;
                padding: 4px 12px;
                font-size: 12px;
                font-weight: 500;
                font-family: "Inter", "Segoe UI", sans-serif;
            }
            QWidget#contToggle QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.08);
                color: #FFFFFF;
            }
            QWidget#contToggle QPushButton[activo="true"] {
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

    # Contenedor para la seccion Entrenar
    def areaEntrenamiento(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("areaEntrenamiento")
        panel.setStyleSheet("""
        QWidget#areaEntrenamiento {
        }
        """)
        panelLayout = QVBoxLayout(panel)

        # Cargamos los componentes al panel.
        panelLayout.addWidget(self.cargarMaterial())
        panelLayout.addStretch(1)
        return panel

    def cargarMaterial(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("cargarMaterial")
        panel.setContentsMargins(16, 16, 16, 16)
        panel.setStyleSheet("""
        QWidget#cargarMaterial {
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
        QWidget#contFile {
            background-color: rgba(20, 23, 28, 0.70);
            border: 1px dashed rgba(255, 255, 255, 0.30);
            border-radius: 16px;
        }
        QLabel#lblTipo {
            background-color: transparent;
            color: #FFFFFF;
            font-size: 14px;
            font-weight: 600;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QLabel#lblInfoTipo {
            background-color: transparent;
            color: #CFD7DC;
            font-size: 12px;
            font-weight: 400;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QPushButton#btnSeleccionar {
            background-color: #FFFFFF;
            color: #0B0C0E;
            border: none;
            border-radius: 15px;
            padding: 6px 18px;
            font-size: 12px;
            font-weight: 600;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QPushButton#btnSeleccionar:hover {
            background-color: #F4F6F8;
        }
        QPushButton#btnSeleccionar:pressed {
            background-color: #CFD7DC;
        }
       """)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setSpacing(16)

        # Cabecera de la tarjeta.
        cabecera = QVBoxLayout()
        cabecera.setSpacing(2)

        lblTitulo = QLabel("Cargar y Validar Material")
        lblTitulo.setObjectName("tituloTarjeta")
        lblSubTitulo = QLabel("Sube archivos (.pdf, .txt, .md), texto libre.")
        lblSubTitulo.setObjectName("subtituloTarjeta")

        cabecera.addWidget(lblTitulo)
        cabecera.addWidget(lblSubTitulo)

        #Agregamos la seccion para agregar el documento.
        contFile = QWidget()
        contFile.setObjectName("contFile")
        contFileLay = QHBoxLayout(contFile)
        contFileLay.setContentsMargins(20, 20, 20, 20)
        contFileLay.setSpacing(12)

        icon = QSvgWidget("../assets/icons/file-up.svg")
        icon.setObjectName("iconArchivo")
        icon.setFixedSize(28, 28)

        secText = QVBoxLayout()
        secText.setSpacing(2)
        lblTipo = QLabel("Arrastra documentos aqui para validarlos.")
        lblTipo.setObjectName("lblTipo")
        lblInfoTipo = QLabel("Validacion automatica UTF-8 - Maximo 25MB")
        lblInfoTipo.setObjectName("lblInfoTipo")

        btnSeleccionar = QPushButton("+ Seleccionar archivos")
        btnSeleccionar.setObjectName("btnSeleccionar")
        btnSeleccionar.setMinimumSize(150, 32)



        secText.addWidget(lblTipo)
        secText.addWidget(lblInfoTipo)
        # Los metemos en el widget
        contFileLay.addWidget(icon)
        contFileLay.addSpacing(7)
        contFileLay.addLayout(secText)
        contFileLay.addStretch()
        contFileLay.addWidget(btnSeleccionar)



        panelLayout.addLayout(cabecera)
        panelLayout.addWidget(contFile)
        panelLayout.addStretch()
        return panel


    # Contenedor la vista de Descargas.
    def areaDescarga(self) -> QWidget:
        panel = QWidget()
        panelLayout = QVBoxLayout(panel)

        cardModInstalados = self.modelosInstalados()

        panelLayout.addWidget(self.modelosInstalados())
        panelLayout.addWidget(self.nuevosModelos())
        panelLayout.addStretch()

        return panel

    def modelosInstalados(self) -> QWidget:
        panel = QWidget()
        panelLayout = QVBoxLayout(panel)

        # Cabecera de la tarjeta.
        cabecera = QHBoxLayout()

        contCabInfo = QVBoxLayout()

        #Titulo y subtitulo de la tarjeta de seccion descarhados.
        lblTituloDes = QLabel("Modelos locales instalados")
        lblSubTituloDes = QLabel("Elige qué modelo GGUF ejecuta las respuestas sin conexión a internet.")
        contCabInfo.addWidget(lblTituloDes)
        contCabInfo.addWidget(lblSubTituloDes)

        # Info extra de los modelos instalados.
        lblInfoExtra = QLabel("txt ejem | 3 Instalados 7GB")

        cabecera.addLayout(contCabInfo)
        cabecera.addStretch()
        cabecera.addWidget(lblInfoExtra)

        panelLayout.addLayout(cabecera)

        return panel

    def nuevosModelos(self) -> QWidget:
        panel = QWidget()
        panelLayout = QVBoxLayout(panel)

        cabecera = QHBoxLayout()

        icono = QSvgWidget("../assets/icons/cloud-download.svg")
        icono.setObjectName("iconoDownload")
        icono.setFixedSize(30, 30)

        contCabInfo = QVBoxLayout()

        lblTitCab = QLabel("Descarga nuevos modelos locales.")
        lblSubCab = QLabel("Para descargar un modelo de IA, busca el modelo especifico de Ollama.")

        contCabInfo.addWidget(lblTitCab)
        contCabInfo.addWidget(lblSubCab)

        # Link para ir a Ollama.
        lblLink = QLabel('<a href="https://ollama.com/search?c=local">Ollama</a>')

        # Guardamos los componentes en la cabecera.
        cabecera.addWidget(icono)
        cabecera.addLayout(contCabInfo)
        cabecera.addStretch()
        cabecera.addWidget(lblLink)

        # Guardamos todo en el layout principal.
        panelLayout.addLayout(cabecera)
        return panel


    # Pie de la aplicación
    def piePagina(self) ->QWidget:
        panel = QWidget()
        panel.setObjectName("pie")
        panel.setFixedHeight(30)
        panel.setStyleSheet("""
                QWidget#pie {
                    background-color: transparent;
                }
                QLabel {
                    color: #CFD7DC;
                    font-size: 12px;
                    font-family: "Inter", "Segoe UI", sans-serif;
                    background-color: transparent;
                }
            """)
        panelLayout = QHBoxLayout(panel)
        panelLayout.setContentsMargins(0, 0, 0, 0)
        panelLayout.setSpacing(6)
        lblNombre = QLabel("Hecho con mucho cariño por:")
        lblNombre.setObjectName("lblPie")
        lblGithub = QLabel('<a href="https://github.com/Dabson10" style="color: #7DD3FC; text-decoration: none;">Github | Dabson :3 </a>')
        lblGithub.setObjectName("lblGithub")
        lblGithub.setOpenExternalLinks(True)

        panelLayout.addStretch()
        panelLayout.addWidget(lblNombre)
        panelLayout.addWidget(lblGithub)
        panelLayout.addStretch()
        return panel







    def registrarFuente(self, rutaFuente: str, fallback: str = "Consolas") -> str:
        ruta = Path(rutaFuente)
        if not ruta.exists():
            print(f"1.No encontre la fuente: {ruta}")
            return fallback
        fontID = QFontDatabase.addApplicationFont(str(ruta))
        if(fontID == -1):
            print(f"2.No se pudo cargar la fuente: {ruta}")
            return fallback

        familias = QFontDatabase.applicationFontFamilies(fontID)
        if not familias:
            return fallback

        print(f"Fuente cargadas -> {familias[0]}")
        return familias[0]


# Main
if __name__ == "__main__":
    app = QApplication(sys.argv)
    fontID = QFontDatabase.addApplicationFont("../assets/fonts/Basteleur-Bold.ttf")
    familias = QFontDatabase.applicationFontFamilies(fontID)
    nombreFuente = familias[0] if familias else "Consolas"
    window = VentanaPrincipal()
    window.show()
    sys.exit(app.exec())