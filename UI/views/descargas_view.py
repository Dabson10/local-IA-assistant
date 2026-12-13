from PyQt6.QtCore import Qt
from PyQt6.QtSvgWidgets import QSvgWidget
from ..paths import *
from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QVBoxLayout,
    QWidget,
)

class DescargasView(QWidget):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.setObjectName("areaDescarga")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        layout.addWidget(self.areaDescarga())

    # Contenedor la vista de Descargas.
    def areaDescarga(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("areaDescarga")
        panel.setStyleSheet("""
        QWidget#areaDescarga {
            background-color: transparent;
        }
        """)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setSpacing(14)

        panelLayout.addWidget(self.modelosInstalados())
        panelLayout.addWidget(self.nuevosModelos())
        panelLayout.addStretch()

        return panel

    def modelosInstalados(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("modelosInstalados")
        panel.setContentsMargins(16, 16, 16, 16)
        panel.setStyleSheet("""
        QWidget#modelosInstalados {
            background-color: rgba(38, 46, 51, 0.75);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 16px;
        }
        QLabel#lblTituloDes {
            background-color: transparent;
            color: #FFFFFF;
            font-size: 17px;
            font-weight: 600;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QLabel#lblSubTituloDes {
            background-color: transparent;
            color: #CFD7DC;
            font-size: 12px;
            font-weight: 400;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QLabel#lblInfoExtra {
            background-color: rgba(20, 23, 28, 0.80);
            color: #CFD7DC;
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 12px;
            padding: 5px 12px;
            font-size: 12px;
            font-weight: 500;
            font-family: "JetBrains Mono", "Consolas", monospace;
        }
        """)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setSpacing(12)

        # Cabecera de la tarjeta.
        cabecera = QHBoxLayout()

        contCabInfo = QVBoxLayout()
        contCabInfo.setSpacing(2)

        #Titulo y subtitulo de la tarjeta de seccion descarhados.
        lblTituloDes = QLabel("Modelos locales instalados")
        lblTituloDes.setObjectName("lblTituloDes")
        lblSubTituloDes = QLabel("Elige qué modelo GGUF ejecuta las respuestas sin conexión a internet.")
        lblSubTituloDes.setObjectName("lblSubTituloDes")
        contCabInfo.addWidget(lblTituloDes)
        contCabInfo.addWidget(lblSubTituloDes)

        # Info extra de los modelos instalados.
        lblInfoExtra = QLabel("txt ejem | 3 Instalados 7GB")
        lblInfoExtra.setObjectName("lblInfoExtra")

        cabecera.addLayout(contCabInfo)
        cabecera.addStretch()
        cabecera.addWidget(lblInfoExtra, alignment=Qt.AlignmentFlag.AlignVCenter)

        panelLayout.addLayout(cabecera)

        return panel

    def nuevosModelos(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("nuevosModelos")
        panel.setContentsMargins(16, 16, 16, 16)
        panel.setStyleSheet("""
        QWidget#nuevosModelos {
            background-color: rgba(38, 46, 51, 0.75);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 16px;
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
        QLabel#lblLink {
            background-color: rgba(20, 23, 28, 0.85);
            border: 1px solid rgba(125, 211, 252, 0.35);
            border-radius: 14px;
            padding: 6px 14px;
            font-size: 12px;
            font-weight: 600;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QLabel#lblLink:hover {
            background-color: rgba(125, 211, 252, 0.15);
        }
        """)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setSpacing(12)

        cabecera = QHBoxLayout()
        cabecera.setSpacing(12)

        icono = QSvgWidget(ruta_icono("cloud-download.svg"))
        icono.setObjectName("iconoDownload")
        icono.setFixedSize(30, 30)

        contCabInfo = QVBoxLayout()
        contCabInfo.setSpacing(2)

        lblTitCab = QLabel("Descarga nuevos modelos locales.")
        lblTitCab.setObjectName("lblTitCab")
        lblSubCab = QLabel("Para descargar un modelo de IA, busca el modelo especifico de Ollama.")
        lblSubCab.setObjectName("lblSubCab")

        contCabInfo.addWidget(lblTitCab)
        contCabInfo.addWidget(lblSubCab)

        # Link para ir a Ollama.
        lblLink = QLabel('<a href="https://ollama.com/search?c=local" style="color: #7DD3FC; text-decoration: none;">Ollama</a>')
        lblLink.setObjectName("lblLink")
        lblLink.setOpenExternalLinks(True)

        # Guardamos los componentes en la cabecera.
        cabecera.addWidget(icono, alignment=Qt.AlignmentFlag.AlignVCenter)
        cabecera.addLayout(contCabInfo)
        cabecera.addStretch()
        cabecera.addWidget(lblLink, alignment=Qt.AlignmentFlag.AlignVCenter)

        # Guardamos todo en el layout principal.
        panelLayout.addLayout(cabecera)
        return panel