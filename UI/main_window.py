import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QPushButton,
                             QVBoxLayout, QLabel, QHBoxLayout)


class VentanaPrincipal(QMainWindow):

    def __init__(self):
        super().__init__()
        self.iniciarVentana()
        self.setCentralWidget(self.contenedorPrincipal())

    def iniciarVentana(self) -> None:
        self.setWindowTitle("Asistente local")
        self.resize(800, 600)
        self.setMinimumSize(400, 300)

    def contenedorPrincipal(self) -> QWidget:
        #Se crea el espacio o en este caso el contenedor de los componentes.
        contenedor = QWidget()

        contenedor.setObjectName("contenedorPrincipal")
        contenedor.setStyleSheet("""
        QWidget#contenedorPrincipal {
        background-color: #B7D0CC;
        }
        """)
        # Se crea un layout, esquema en el que vendra la info de los componentes.
        # Y le decimos en donde empezará, osea el contenedor.
        layout = QVBoxLayout(contenedor)
        # Le agregamos un margen a la interfaz.
        layout.setContentsMargins(1,0,1,5)
        # Un espaciado.
        layout.setSpacing(12)

        cabeceraCont = self.cabecera()
        contenedorBajo = self.areaContenido()

        layout.addWidget(cabeceraCont)
        layout.addWidget(contenedorBajo, stretch=1)
        return contenedor

    def cabecera(self) -> QWidget :
        panel = QWidget()
        panel.setObjectName("cabecera")
        panel.setFixedHeight(64)
        panel.setStyleSheet("""
        QWidget#cabecera{
        background-color: #242432;
        border: 2px solid white;
        border-radius: 5px;
        }
        QLabel#panel{
        color: #FFFF;
        }
        """)

        layout = QHBoxLayout(panel)
        layout.setContentsMargins(0, 0, 0, 0)
        titulo = QLabel("Hola mundo.")
        self.botonPress = QPushButton("Presionar")
        self.botonPress.clicked.connect(self.alPresionar)

        layout.addWidget(titulo)
        layout.addStretch()
        layout.addWidget(self.botonPress)
        return panel
    def areaContenido(self) -> QWidget:
        panel = QWidget()
        layout = QVBoxLayout(panel)

        self.etiqueta = QLabel("Presiona el boton")
        layout.addWidget(self.etiqueta)
        return panel

    def alPresionar(self) -> None:
        self.etiqueta.setText("Se presiono el boton")











if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VentanaPrincipal()
    window.show()
    sys.exit(app.exec())