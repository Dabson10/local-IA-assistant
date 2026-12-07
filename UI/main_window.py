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
            background-image: url("../assets/img/fondo.png");
            background-repeat: no-repeat;
            background-position: center;
            background-color: #161814;
        }
        QWidget#panelIzquierdo {
            background-color: rgba(17, 19, 15, 0.88);
            border-right: 1px solid rgba(239, 242, 234, 0.14);
        }
        QWidget#panelIzquierdo QPushButton {
            background-color: transparent;
            border: none;
            border-radius: 10px;
        }
        QWidget#panelIzquierdo QPushButton:hover {
            background-color: rgba(239, 242, 234, 0.08);
        }
        QWidget#panelIzquierdo QPushButton[activo="true"] {
            background-color: #EFF2EA;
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
        panel.setStyleSheet("""
        QWidget#panelIzquierdo {
            # border-right: 1px solid rgba(239, 242, 234, 0.14);
        }
        
        QWidget#panelIzquierdo QPushButton {
            background-color: transparent;
            border: none;
            border-radius: 10px;
        }
        
        QWidget#panelIzquierdo QPushButton:hover {
            background-color: rgba(239, 242, 234, 0.08);
        }
        
        QWidget#panelIzquierdo QPushButton:pressed {
            background-color: rgba(239, 242, 234, 0.14);
        }
        
        QWidget#panelIzquierdo QPushButton[activo="true"] {
            background-color: #EFF2EA;
            border-radius: 12px;
        }""")
        panel.setFixedWidth(64)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setContentsMargins(10, 14, 10, 14)
        panelLayout.setSpacing(12)
        panelLayout.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        icon = QSvgWidget("../assets/icons/terminal.svg")
        icon.setFixedSize(35, 35)
        # Boton para la seccion de identidad
        btnIdentidad = QPushButton()
        btnIdentidad.setIcon(QIcon("../assets/icons/bot.svg"))
        btnIdentidad.setIconSize(QSize(22, 22))
        btnIdentidad.setFixedSize(24,24)
        # Boton para la seccion de entrenamiento.
        btnEntrenar = QPushButton()
        btnEntrenar.setIcon(QIcon("../assets/icons/database.svg"))
        btnEntrenar.setIconSize(QSize(22, 22))
        btnEntrenar.setFixedSize(24, 24)
        # Boton para la seccion de chat
        btnChat = QPushButton()
        btnChat.setIcon(QIcon("../assets/icons/message.svg"))
        btnChat.setIconSize(QSize(22, 22))
        btnChat.setFixedSize(24, 24)

        panelLayout.addWidget(icon)
        panelLayout.addWidget(btnIdentidad)
        panelLayout.addWidget(btnEntrenar)
        panelLayout.addWidget(btnChat)
        panelLayout.addStretch()
        return panel
    def barraLateral(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("panelIzquierdo")
        panel.setStyleSheet("""
        QWidget#panelIzquierdo {
            # border-right: 1px solid rgba(239, 242, 234, 0.14);
        }
        
        QWidget#panelIzquierdo QPushButton {
            background-color: transparent;
            border: none;
            border-radius: 10px;
        }
        
        QWidget#panelIzquierdo QPushButton:hover {
            background-color: rgba(239, 242, 234, 0.08);
        }
        
        QWidget#panelIzquierdo QPushButton:pressed {
            background-color: rgba(239, 242, 234, 0.14);
        }
        
        QWidget#panelIzquierdo QPushButton[activo="true"] {
            background-color: #EFF2EA;
            border-radius: 12px;
        }""")
        panel.setFixedWidth(64)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setContentsMargins(10, 14, 10, 14)
        panelLayout.setSpacing(12)
        panelLayout.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        icon = QSvgWidget("../assets/icons/terminal.svg")
        icon.setFixedSize(35, 35)
        # Boton para la seccion de identidad
        btnIdentidad = QPushButton()
        btnIdentidad.setIcon(QIcon("../assets/icons/bot.svg"))
        btnIdentidad.setIconSize(QSize(22, 22))
        btnIdentidad.setFixedSize(24,24)
        # Boton para la seccion de entrenamiento.
        btnEntrenar = QPushButton()
        btnEntrenar.setIcon(QIcon("../assets/icons/database.svg"))
        btnEntrenar.setIconSize(QSize(22, 22))
        btnEntrenar.setFixedSize(24, 24)
        # Boton para la seccion de chat
        btnChat = QPushButton()
        btnChat.setIcon(QIcon("../assets/icons/message.svg"))
        btnChat.setIconSize(QSize(22, 22))
        btnChat.setFixedSize(24, 24)

        panelLayout.addWidget(icon)
        panelLayout.addWidget(btnIdentidad)
        panelLayout.addWidget(btnEntrenar)
        panelLayout.addWidget(btnChat)
        panelLayout.addStretch()
        return panel


    def contenedorPrincipal(self) -> QWidget:
        #Se crea el espacio o en este caso el contenedor de los componentes.
        contenedor = ContenedorPrincipal("../assets/image/fondo.jpg")

        contenedor.setObjectName("contenedorPrincipal")
        # Estilos del contenedor principal o de la ventana en general.
        contenedor.setStyleSheet("""
                QWidget#contenedorPrincipal {
                    background-color: #161814;
                    color: #EFF2EA;
                }
                QWidget#contenedorPrincipal QLabel {
                    background-color: transparent;
                    color: #EFF2EA;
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
        contenedorBajo = self.areaPersonalidad()
        piePagina = self.piePagina()

        layout.addWidget(cabeceraCont)
        layout.addWidget(contenedorBajo)
        return contenedor


    # Cabecera de la app.
    def cabecera(self) -> QWidget :
        fuente = self.registrarFuente("../assets/fonts/PFPixelscriptPro.ttf", fallback="Consolas")
        panel = QWidget()
        panel.setObjectName("cabecera")
        panel.setFixedHeight(55)
        panel.setStyleSheet(f"""
                QWidget#cabecera {{
                    background-color: #161814;
                }}
                QLabel#titulo {{
                    color: #EFF2EA;
                    font-size: 25px;
                    font-family: "{fuente}";
                    background-color: transparent;
                }}
            """)

        layout = QHBoxLayout(panel)
        layout.setContentsMargins(0, 0, 0, 0)
        titulo = QLabel("Ayudante Local :3")
        titulo.setObjectName("titulo")


        #Subcontenedor con botones.
        contBotones = QWidget()
        contBotones.setObjectName("contBotones")
        contBotones.setFixedHeight(40)
        subLayout = QHBoxLayout(contBotones)
        subLayout.setContentsMargins(10, 0, 10, 0)
        subLayout.setSpacing(20)
        # Creamos los componentes.
        lblEstado = QLabel("Sincronizado")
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
        layout.addWidget(contBotones)

        return panel

    # Contenedor para la seccion Personalidad.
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
    # Contenedor para la Identidad del modelo.(cont izquierdo)
    def identidadModeloView(self) -> QWidget:
        # Creo el panel de la seccion identidad.
        panel = QWidget()
        panel.setObjectName("identidadModeloView")
        panel.setStyleSheet("""
            QWidget#identidadModeloView {
                background-color: #1E211B;
                border: 1px solid #EFF2EA;
                border-radius: 16px;
            }
            QWidget#identidadModeloView QLabel {
                background-color: transparent;
                color: #A6AC9F;
            }
            QLineEdit {
                background-color: #161814;
                color: #EFF2EA;
                border: 1px solid #A6AC9F;
                border-radius: 8px;
                padding: 8px 10px;
            }
            QLineEdit:focus {
                border: 1.5px solid #EFF2EA;
            }
            QComboBox {
                background-color: #161814;
                color: #EFF2EA;
                border: 1px solid #A6AC9F;
                border-radius: 8px;
                padding: 7px 10px;
            }
            QComboBox:focus {
                border: 1.5px solid #EFF2EA;
            }
            QComboBox::drop-down {
                border: none;
                width: 24px;
            }
            QComboBox QAbstractItemView {
                background-color: #1E211B;
                color: #EFF2EA;
                border: 1px solid #A6AC9F;
                selection-background-color: #EFF2EA;
                selection-color: #161814;
            }
        """)
        # Layout para pintar el diseño del panel.
        panelLayout = QVBoxLayout(panel)
        # ==================CABECERA====================
        # Contenedor de la cabecera.
        contCabecera = QHBoxLayout()
        # Contenedor para titulos en la cabecera.
        contTile = QVBoxLayout()
        titulo = QLabel("IDENTIDAD DEL MODELO.")
        subtitulo = QLabel("Nombre, imagen y tono.")
        contTile.addWidget(titulo) #Asignamos.
        contTile.addWidget(subtitulo)


        # Ahora a la cabecera agregamos la columna con titulo y subtitulo, junto con el otro contenedor
        # de botones.
        contCabecera.addLayout(contTile)
        contCabecera.addStretch()

        # Ahora agregamos un contendor vertical para labels e inputs.
        contEstructura = QVBoxLayout()
        contEstructura.setSpacing(10)
        lbNombre = QLabel("NOMBRE DE LA IA")
        inNombre = QLineEdit()
        inNombre.setPlaceholderText("Ej. JOI")

        # Combos horizontales.
        contComboH = QHBoxLayout()
        # Combo y label junto.
        contComLabel1 = QVBoxLayout()
        contComLabel2 = QVBoxLayout()
        lbHablar = QLabel("FORMA DE HABLAR")
        combHablar = QComboBox()
        combHablar.addItems(["Sin edad definida", "Joven y energética",
                             "Adulta y serena", "Veterana y sabia"])
        lbGenero = QLabel("GENERO")
        combGenero = QComboBox()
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



        # Agregamos los layouts extra a el panel principal.
        panelLayout.addLayout(contCabecera)
        panelLayout.addLayout(contEstructura)
        panelLayout.addStretch()
        return panel
    # Contenedor para el comportamiento (Con derecho).
    def caracterComportamientoView(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("caracterComportamientoView")
        panel.setStyleSheet("""
            QWidget#caracterComportamientoView {
                background-color: #1E211B;
                border: 1px solid #EFF2EA;
                border-radius: 16px;
            }
            QWidget#caracterComportamientoView QLabel {
                background-color: transparent;
                color: #A6AC9F;
            }
            QPlainTextEdit {
                background-color: #161814;
                color: #EFF2EA;
                border: 1px solid #A6AC9F;
                border-radius: 8px;
                padding: 8px 10px;
            }
            QPlainTextEdit:focus {
                border: 1.5px solid #EFF2EA;
            }
            QComboBox {
                background-color: #161814;
                color: #EFF2EA;
                border: 1px solid #A6AC9F;
                border-radius: 8px;
                padding: 7px 10px;
            }
            QComboBox:focus {
                border: 1.5px solid #EFF2EA;
            }
            QComboBox::drop-down {
                border: none;
                width: 24px;
            }
            QComboBox QAbstractItemView {
                background-color: #1E211B;
                color: #EFF2EA;
                border: 1px solid #A6AC9F;
                selection-background-color: #EFF2EA;
                selection-color: #161814;
            }
            QPushButton {
                background-color: #1E211B;
                color: #EFF2EA;
                border: 1px solid #A6AC9F;
                border-radius: 10px;
                padding: 6px 14px;
            }
            QPushButton:hover {
                background-color: #11130F;
            }
        """)
        panelLayout = QVBoxLayout(panel)

        # Contenedor de la cabera
        cabecera = QHBoxLayout()

        # Contenedor para titulo y subtitulo.
        contTitle = QVBoxLayout()
        title = QLabel("CARÁCTER Y COMPORTAMIENTO")
        subTitle = QLabel("Pasa un texto plano o documento.")
        contTitle.addWidget(title)
        contTitle.addWidget(subTitle)

        # Contenedor para los botones.
        contBotones = QHBoxLayout()
        self.btnTexto = QPushButton("Texto")
        self.btnArchivo = QPushButton("Archivo")
        contBotones.addWidget(self.btnTexto)
        contBotones.addWidget(self.btnArchivo)

        # Agregamos en la cabcera los respectivos contenedores.
        cabecera.addLayout(contTitle)
        cabecera.addLayout(contBotones)

        # Contenedor para las cajas de texto
        contCajas = QVBoxLayout()
        lbCaracter = QLabel("REGLAS DE CARACTER.")
        boxCaracter = QPlainTextEdit()
        boxCaracter.setPlaceholderText("Ingrese caracteristicas de caracter.")
        boxCaracter.setMaximumHeight(80)
        # Aqui podrias agregar la linea media, pero eso arreglalo despues.
        lbComportamiento = QLabel("REGLAS DE COMPORTAMIENTO.")
        boxComportamiento = QPlainTextEdit()
        boxComportamiento.setPlaceholderText("Ingrese caracteristicas de comportamiento.")
        boxComportamiento.setMaximumHeight(80)

        lbMasInfo = QLabel("SI FALTA INFORMACIÓN")
        comboMasInfo = QComboBox()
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


    # Pie de la aplicación
    def piePagina(self) ->QWidget:
        panel = QWidget()
        panel.setObjectName("pie")
        panel.setFixedHeight(30)
        panel.setStyleSheet("""
                QWidget#piePagina {
                    background-color: transparent;
                }
                QLabel {
                    color: #A6AC9F;
                    font-size: 14px;
                    background-color: transparent;
                }
                QLabel a {
                    color: #EFF2EA;
                    text-decoration: none;
                }
            """)
        panelLayout = QHBoxLayout(panel)
        panelLayout.setContentsMargins(0, 0, 0, 0)
        panelLayout.setSpacing(6)
        lblNombre = QLabel("Hecho con mucho cariño por:")
        lblGithub = QLabel('<a href="https://github.com/Dabson10">Github | Dabson :3 </a>')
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
    fontID = QFontDatabase.addApplicationFont("../assets/fonts/PFPixelscriptPro.ttf")
    familias = QFontDatabase.applicationFontFamilies(fontID)
    nombreFuente = familias[0] if familias else "Consolas"
    window = VentanaPrincipal()
    window.show()
    sys.exit(app.exec())