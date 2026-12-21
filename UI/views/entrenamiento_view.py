from PyQt6.QtCore import Qt
from PyQt6.QtSvgWidgets import QSvgWidget
import os
from ..paths import *
from PyQt6.QtWidgets import (
    QHBoxLayout, QLabel, QPlainTextEdit, QPushButton,
    QStackedWidget, QVBoxLayout, QWidget, QFileDialog
)

class EntrenamientoView(QWidget):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.setObjectName("areaEntrenamiento")
        self.archivosSelec = []

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.areaEntrenamiento())

    def areaEntrenamiento(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("areaEntrenamiento")
        panel.setStyleSheet("""
        QWidget#areaEntrenamiento {
            background-color: transparent;
        }
        """)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setSpacing(14)

        # Cargamos los componentes al panel.
        panelLayout.addWidget(self.cargarMaterial())
        panelLayout.addWidget(self.materialCargadoView())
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
        QWidget#contToggleMaterial {
            background-color: rgba(20, 23, 28, 0.80);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 16px;
        }
        QPushButton#btnModoArchivos,
        QPushButton#btnModoTexto {
            background-color: transparent;
            color: #CFD7DC;
            border: none;
            border-radius: 12px;
            padding: 4px 12px;
            font-size: 12px;
            font-weight: 500;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QPushButton#btnModoArchivos:hover,
        QPushButton#btnModoTexto:hover {
            background-color: rgba(255, 255, 255, 0.08);
            color: #FFFFFF;
        }
        QPushButton#btnModoArchivos[activo="true"],
        QPushButton#btnModoTexto[activo="true"] {
            background-color: #FFFFFF;
            color: #0B0C0E;
            font-weight: 600;
        }
        QWidget#contFile {
            background-color: rgba(20, 23, 28, 0.70);
            border: 1px dashed rgba(255, 255, 255, 0.30);
            border-radius: 16px;
        }
        QWidget#contTextoLibre {
            background-color: rgba(20, 23, 28, 0.70);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 16px;
        }
        QPlainTextEdit#boxTextoLibre {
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
        QPlainTextEdit#boxTextoLibre:focus {
            border: 1px solid #7DD3FC;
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
        QPushButton#btnSeleccionar,
        QPushButton#btnAgregarTexto {
            background-color: #FFFFFF;
            color: #0B0C0E;
            border: none;
            border-radius: 15px;
            padding: 6px 18px;
            font-size: 12px;
            font-weight: 600;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QPushButton#btnSeleccionar:hover,
        QPushButton#btnAgregarTexto:hover {
            background-color: #F4F6F8;
        }
        QPushButton#btnSeleccionar:pressed,
        QPushButton#btnAgregarTexto:pressed {
            background-color: #CFD7DC;
        }
       """)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setSpacing(16)

        # Cabecera de la tarjeta.
        cabecera = QHBoxLayout()
        cabTextos = QVBoxLayout()
        cabTextos.setSpacing(2)

        lblTitulo = QLabel("Cargar y Validar Material")
        lblTitulo.setObjectName("tituloTarjeta")
        lblSubTitulo = QLabel("Sube archivos (.pdf, .txt, .md), texto libre, pares Q&A o código Python.")
        lblSubTitulo.setObjectName("subtituloTarjeta")

        cabTextos.addWidget(lblTitulo)
        cabTextos.addWidget(lblSubTitulo)

        contToggleMaterial = QWidget()
        contToggleMaterial.setObjectName("contToggleMaterial")
        toggleLay = QHBoxLayout(contToggleMaterial)
        toggleLay.setContentsMargins(4, 4, 4, 4)
        toggleLay.setSpacing(4)

        self.btnModoArchivos = QPushButton("Archivos")
        self.btnModoArchivos.setObjectName("btnModoArchivos")
        self.btnModoArchivos.setProperty("activo", True)

        toggleLay.addWidget(self.btnModoArchivos)

        cabecera.addLayout(cabTextos)
        cabecera.addStretch()
        cabecera.addWidget(contToggleMaterial, alignment=Qt.AlignmentFlag.AlignVCenter)

        # Stack para cambiar entre carga de archivos y texto libre.
        self.stackMaterial = QStackedWidget()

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

        self.stackMaterial.addWidget(contFile)

        panelLayout.addLayout(cabecera)
        panelLayout.addWidget(self.stackMaterial)
        return panel

    def materialCargadoView(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("materialCargadoView")
        panel.setStyleSheet("""
        QWidget#materialCargadoView {
            background-color: rgba(20, 23, 28, 0.90);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 16px;
        }
        QLabel#lblMatTitulo {
            background-color: transparent;
            color: #FFFFFF;
            font-size: 13px;
            font-weight: 600;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QLabel#lblMatBadge {
            background-color: rgba(255, 255, 255, 0.10);
            color: #6EE7B7;
            border-radius: 10px;
            padding: 3px 10px;
            font-size: 11px;
            font-family: "JetBrains Mono", "Consolas", monospace;
        }
        QWidget#itemMaterial {
            background-color: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.10);
            border-radius: 10px;
        }
        QLabel#lblItemMatNombre {
            background-color: transparent;
            color: #FFFFFF;
            font-size: 12px;
            font-weight: 600;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QLabel#lblItemMatInfo {
            background-color: transparent;
            color: #CFD7DC;
            font-size: 11px;
            font-family: "JetBrains Mono", "Consolas", monospace;
        }
        QLabel#lblMatVacio {
            background-color: transparent;
            color: #CFD7DC;
            font-size: 12px;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        """)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setContentsMargins(16, 14, 16, 14)
        panelLayout.setSpacing(10)

        cab = QHBoxLayout()
        self.lblMatTitulo = QLabel("Material seleccionado")
        self.lblMatTitulo.setObjectName("lblMatTitulo")
        self.lblMatBadge = QLabel("0 elementos")
        self.lblMatBadge.setObjectName("lblMatBadge")
        cab.addWidget(self.lblMatTitulo)
        cab.addStretch()
        cab.addWidget(self.lblMatBadge)

        self.layoutListaMaterial = QVBoxLayout()
        self.layoutListaMaterial.setSpacing(8)
        self.actualizarListaMaterial()

        panelLayout.addLayout(cab)
        panelLayout.addLayout(self.layoutListaMaterial)
        return panel

    def actualizarListaMaterial(self) -> None:
        while self.layoutListaMaterial.count():
            item = self.layoutListaMaterial.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()

        self.lblMatBadge.setText(f"{len(self.archivosSelec)} elementos")

        if not self.archivosSelec:
            lblVacio = QLabel("Aún no has seleccionado archivos ni agregado texto libre.")
            lblVacio.setObjectName("lblMatVacio")
            self.layoutListaMaterial.addWidget(lblVacio)
            return

        for entrada in self.archivosSelec:
            fila = QWidget()
            fila.setObjectName("itemMaterial")
            filaLay = QHBoxLayout(fila)
            filaLay.setContentsMargins(12, 8, 12, 8)

            nombre, detalle = entrada
            lblNombre = QLabel(nombre)
            lblNombre.setObjectName("lblItemMatNombre")
            lblInfo = QLabel(detalle)
            lblInfo.setObjectName("lblItemMatInfo")

            filaLay.addWidget(lblNombre)
            filaLay.addStretch()
            filaLay.addWidget(lblInfo)
            self.layoutListaMaterial.addWidget(fila)

    def agregarTextoLibre(self) -> None:
        texto = self.boxTextoLibre.toPlainText().strip()
        if not texto:
            return
        resumen = texto[:40] + ("..." if len(texto) > 40 else "")
        self.archivosSelec.append((f"Texto libre: {resumen}", f"{len(texto)} chars · UTF-8"))
        self.boxTextoLibre.clear()
        self.actualizarListaMaterial()

    def abrirCarpeta(self) -> None:
        # Establecemos una ruta por default.
        rutaExpandida = os.path.expanduser("~/Documents")
        rutaDefinida = os.path.abspath(rutaExpandida)
        filtros = "Todos los archivos (*);; Documentos (*.pdf *.docx *.xlsx *.xls *.xlsm *.txt *.md);;Imágenes (*.png *.jpg *.jpeg)"

        archivos, _ = QFileDialog.getOpenFileNames(
            self,
            "Seleccione archivos.",
            rutaDefinida,
            filtros
        )

        if not archivos:
            print("No se selecciono ningun archivo")
            return

        for ruta in archivos:
            nombre = os.path.basename(ruta)
            tam_kb = max(1, os.path.getsize(ruta) // 1024) if os.path.exists(ruta) else 0
            self.archivosSelec.append((nombre, f"{tam_kb} KB · Listo para validar"))
            print(" -", ruta)

        self.actualizarListaMaterial()