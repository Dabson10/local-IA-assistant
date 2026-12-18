import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from UI.fondo_widget import ContenedorPrincipal
from UI.paths import ruta_fonts, ruta_imagen, ruta_icono
from UI.views import PersonalidadView, EntrenamientoView, ChatView, DescargasView
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon
from PyQt6.QtSvgWidgets import QSvgWidget
from PyQt6.QtGui import QFontDatabase
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QPushButton,
                             QVBoxLayout, QLabel, QHBoxLayout, QPlainTextEdit,
                             QStackedWidget)


class VentanaPrincipal(QMainWindow):

    def __init__(self):
        super().__init__()
        self.iniciarVentana()
        self.setCentralWidget(self.contenedorGeneral())

    # Ventana principal.
    def iniciarVentana(self) -> None:
        self.setWindowTitle("Asistente local")
        self.resize(1024, 700)
        self.setMinimumSize(900, 680)
    # Esta función contendrá todos los contenedores por separado o agrupados.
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
        QPushButton#btnIdentidad,
        QPushButton#btnEntrenar,
        QPushButton#btnChat,
        QPushButton#btnDown {
            background-color: transparent;
            border: none;
            border-radius: 18px;
        }
        QPushButton#btnIdentidad:hover,
        QPushButton#btnEntrenar:hover,
        QPushButton#btnChat:hover,
        QPushButton#btnDown:hover {
            background-color: rgba(255, 255, 255, 0.10);
        }
        QPushButton#btnIdentidad[activo="true"],
        QPushButton#btnEntrenar[activo="true"],
        QPushButton#btnChat[activo="true"],
        QPushButton#btnDown[activo="true"] {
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

        QPushButton#btnIdentidad,
        QPushButton#btnEntrenar,
        QPushButton#btnChat,
        QPushButton#btnDown {
            background-color: transparent;
            border: none;
            border-radius: 18px;
        }

        QPushButton#btnIdentidad:hover,
        QPushButton#btnEntrenar:hover,
        QPushButton#btnChat:hover,
        QPushButton#btnDown:hover {
            background-color: rgba(255, 255, 255, 0.10);
        }

        QPushButton#btnIdentidad:pressed,
        QPushButton#btnEntrenar:pressed,
        QPushButton#btnChat:pressed,
        QPushButton#btnDown:pressed {
            background-color: rgba(255, 255, 255, 0.18);
        }

        QPushButton#btnIdentidad[activo="true"],
        QPushButton#btnEntrenar[activo="true"],
        QPushButton#btnChat[activo="true"],
        QPushButton#btnDown[activo="true"] {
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

        icon = QSvgWidget(ruta_icono("terminal.svg"))
        icon.setObjectName("iconoMarca")
        icon.setFixedSize(30, 30)
        # Boton para la seccion de identidad
        self.btnIdentidad = QPushButton()
        self.btnIdentidad.setObjectName("btnIdentidad")
        self.btnIdentidad.setIcon(QIcon(ruta_icono("bot.svg")))
        self.btnIdentidad.setIconSize(QSize(25, 25))
        self.btnIdentidad.setFixedSize(36, 36)
        self.btnIdentidad.setProperty("activo", True)
        self.btnIdentidad.clicked.connect(lambda: self.cambiarSeccion(0, self.btnIdentidad))
        # Boton para la seccion de entrenamiento.
        self.btnEntrenar = QPushButton()
        self.btnEntrenar.setObjectName("btnEntrenar")
        self.btnEntrenar.setIcon(QIcon(ruta_icono("database-config.svg")))
        self.btnEntrenar.setIconSize(QSize(25, 25))
        self.btnEntrenar.setFixedSize(36, 36)
        self.btnEntrenar.setProperty("activo", False)
        self.btnEntrenar.clicked.connect(lambda: self.cambiarSeccion(1, self.btnEntrenar))
        # Boton para la seccion de chat
        self.btnChat = QPushButton()
        self.btnChat.setObjectName("btnChat")
        self.btnChat.setIcon(QIcon(ruta_icono("message.svg")))
        self.btnChat.setIconSize(QSize(25, 25))
        self.btnChat.setFixedSize(36, 36)
        self.btnChat.setProperty("activo", False)
        self.btnChat.clicked.connect(lambda: self.cambiarSeccion(2, self.btnChat))
        # Boton para la seccion de descargas.
        self.btnDown = QPushButton()
        self.btnDown.setObjectName("btnDown")
        self.btnDown.setIcon(QIcon(ruta_icono("download.svg")))
        self.btnDown.setIconSize(QSize(25, 25))
        self.btnDown.setFixedSize(36, 36)
        self.btnDown.setProperty("activo", False)
        self.btnDown.clicked.connect(lambda: self.cambiarSeccion(3, self.btnDown))

        self.botonesNav = [self.btnIdentidad, self.btnEntrenar, self.btnChat, self.btnDown]

        panelLayout.addWidget(icon, alignment=Qt.AlignmentFlag.AlignCenter)
        panelLayout.addStretch()
        panelLayout.addWidget(self.btnIdentidad, alignment=Qt.AlignmentFlag.AlignCenter)
        panelLayout.addWidget(self.btnEntrenar, alignment=Qt.AlignmentFlag.AlignCenter)
        panelLayout.addWidget(self.btnChat, alignment=Qt.AlignmentFlag.AlignCenter)
        panelLayout.addStretch(115)
        panelLayout.addWidget(self.btnDown, alignment=Qt.AlignmentFlag.AlignCenter)
        return panel

    def cambiarSeccion(self, indice: int, botonActivo: QPushButton) -> None:
        self.stack.setCurrentIndex(indice)
        for boton in self.botonesNav:
            boton.setProperty("activo", boton is botonActivo)
            boton.style().unpolish(boton)
            boton.style().polish(boton)

    #Contenedor que mostrara la cabecera y las otras ventanas de cada sección
    def contenedorPrincipal(self) -> QWidget:
        #Se crea el espacio o en este caso el contenedor de los componentes.
        contenedor = ContenedorPrincipal(ruta_imagen("fondo.jpg"), radio=24)

        contenedor.setObjectName("contenedorPrincipal")
        # Estilos del contenedor principal o de la ventana en general.
        contenedor.setStyleSheet("""
                QWidget#contenedorPrincipal {
                    background-color: transparent;
                    color: #F4F6F8;
                    border: 1px solid rgba(255, 255, 255, 0.15);
                    border-radius: 24px;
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

        self.stack = QStackedWidget(contenedor)

        self.vista_perso = PersonalidadView(self.stack)
        self.vista_entrenar = EntrenamientoView(self.stack)
        self.vista_chat = ChatView(self.stack)
        self.vista_desc = DescargasView(self.stack)

        indicePerso = self.stack.addWidget(self.vista_perso)
        indiceEntrenar = self.stack.addWidget(self.vista_entrenar)
        indiceChat = self.stack.addWidget(self.vista_chat)
        indiceDesc = self.stack.addWidget(self.vista_desc)


        layout.addWidget(cabeceraCont)
        layout.addWidget(self.stack)
        return contenedor

    # Cabecera de la app.
    def cabecera(self) -> QWidget :
        fuente = self.registrarFuente(ruta_fonts("Basteleur-Bold.ttf"), fallback="Consolas")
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

    # Pie de la aplicación
    def piePagina(self) ->QWidget:
        panel = QWidget()
        panel.setObjectName("pie")
        panel.setFixedHeight(30)
        panel.setStyleSheet("""
                QWidget#pie {
                    background-color: transparent;
                }
                QLabel#lblPie,
                QLabel#lblGithub {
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

    #Función para agregar diferentes tipografias registradas.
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
    fontID = QFontDatabase.addApplicationFont(ruta_fonts("Basteleur-Bold.ttf"))
    familias = QFontDatabase.applicationFontFamilies(fontID)
    nombreFuente = familias[0] if familias else "Consolas"
    window = VentanaPrincipal()
    window.show()
    sys.exit(app.exec())