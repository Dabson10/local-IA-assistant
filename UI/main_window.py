import sys
from operator import contains
from pathlib import Path
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFontDatabase
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QPushButton,
                             QVBoxLayout, QLabel, QInputDialog, QLineEdit,
                             QComboBox, QHBoxLayout)


class VentanaPrincipal(QMainWindow):

    def __init__(self):
        super().__init__()
        self.iniciarVentana()
        self.setCentralWidget(self.contenedorPrincipal())

    def iniciarVentana(self) -> None:
        self.setWindowTitle("Asistente local")
        self.resize(1024, 700)
        self.setMinimumSize(900, 680)

    def contenedorPrincipal(self) -> QWidget:
        #Se crea el espacio o en este caso el contenedor de los componentes.
        contenedor = QWidget()

        contenedor.setObjectName("contenedorPrincipal")
        # Estilos del contenedor principal o de la ventana en general.
        contenedor.setStyleSheet(f"""
        QWidget#contenedorPrincipal {{
        }}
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
        QWidget#cabecera{{
        background-color: #A5BFCC;
        }}
        QLabel#titulo{{
            color: #FFFFFF;
            font-size: 25px;
            font-family: "{fuente}";
            }}
        
        QWidget#contBotones{{
            border: 2px solid #FFFFFF;
            border-radius: 20px;
        }}
        QPushButton#btnChat{{
            background: #FFFFFF;
            color: #000000;
            border-radius: 10px;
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
        self.btnChat = QPushButton("Chat")
        self.btnChat.setObjectName("btnChat")
        self.btnPersonalidad = QPushButton("Personalidad")
        self.btnEntrenar = QPushButton("Entrenar")


        # Pintamos los componentes en el subcontenedor.
        subLayout.addWidget(self.btnPersonalidad, stretch=1)
        subLayout.addWidget(self.btnChat, stretch=1)
        subLayout.addWidget(self.btnEntrenar, stretch=1)

        # Plasmamos los componentes en el contenedor principal.
        layout.addWidget(titulo)
        layout.addStretch()
        layout.addWidget(contBotones)

        return panel

    # Contenedores principales de la app.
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

    def identidadModeloView(self) -> QWidget:
        # Creo el panel de la seccion identidad.
        panel = QWidget()
        panel.setObjectName("identidadModeloView")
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

        # Contenedor de botones en cabecera.
        contBotones = QHBoxLayout()
        status = QLabel("Sincronizando")
        self.btnRestablecer = QPushButton("Restablecer")
        self.btnAplicar = QPushButton("Aplicar")
        contBotones.addWidget(status)
        contBotones.addWidget(self.btnRestablecer)
        contBotones.addWidget(self.btnAplicar)

        # Ahora a la cabecera agregamos la columna con titulo y subtitulo, junto con el otro contenedor
        # de botones.
        contCabecera.addLayout(contTile)
        contCabecera.addStretch()
        contCabecera.addLayout(contBotones)

        # Ahora agregamos un contendor vertical para labels e inputs.
        contEstructura = QVBoxLayout()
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

        return panel

    def caracterComportamientoView(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("caracterComportamientoView")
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

        # Ahora al panel agregamos los otros layouts
        panelLayout.addLayout(cabecera)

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