from tabnanny import check

from PyQt6.QtSvgWidgets import QSvgWidget
import os
import platform
import subprocess
from ..paths import *
from PyQt6.QtWidgets import (
    QHBoxLayout, QLabel, QPushButton, QVBoxLayout,
    QWidget, QFileDialog
)

class EntrenamientoView(QWidget):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.setObjectName("areaEntrenamiento")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.areaEntrenamiento())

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

        icon = QSvgWidget(ruta_icono("file-up.svg"))
        icon.setObjectName("iconArchivo")
        icon.setFixedSize(28, 28)

        secText = QVBoxLayout()
        secText.setSpacing(2)
        lblTipo = QLabel("Arrastra documentos aqui para validarlos.")
        lblTipo.setObjectName("lblTipo")
        lblInfoTipo = QLabel("Validacion automatica UTF-8 - Maximo 25MB")
        lblInfoTipo.setObjectName("lblInfoTipo")

        self.btnSeleccionar = QPushButton("+ Seleccionar archivos")
        self.btnSeleccionar.setObjectName("btnSeleccionar")
        self.btnSeleccionar.setMinimumSize(150, 32)
        self.btnSeleccionar.clicked.connect(self.abrirCarpeta)


        secText.addWidget(lblTipo)
        secText.addWidget(lblInfoTipo)
        # Los metemos en el widget
        contFileLay.addWidget(icon)
        contFileLay.addSpacing(7)
        contFileLay.addLayout(secText)
        contFileLay.addStretch()
        contFileLay.addWidget(self.btnSeleccionar)


        panelLayout.addLayout(cabecera)
        panelLayout.addWidget(contFile)
        panelLayout.addStretch()
        return panel

    def abrirCarpeta(self) -> None:
        # Establecemos una ruta por default.
        rutaExpandida = os.path.expanduser("~/Documents")
        rutaDefinida = os.path.abspath(rutaExpandida)
        filtros = "Todos los archivos (*);; Documentos (*.pdf *.docx *.xlsx *.xls *.xlsm);;Imágenes (*.png *.jpg *.jpeg)"

        # Si no se encuentra mostramos error y regresamos antes que se arruine todo.


        archivos, _ = QFileDialog.getOpenFileNames(
            self,
            "Seleccione archivos.",
            rutaDefinida,
            filtros
        )

        if not archivos:
            print("No se selecciono ningun archivo")
            return

        self.archivosSelec = archivos
        print(f"Archivos seleccionados: {len(self.archivosSelec)}")
        for ruta in archivos:
            print(" -", ruta)
        #Despues de tener los archivos estos se mueven en la carpeta dentro de la app y se guarda la ubicación de estos archivos.