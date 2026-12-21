from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtSvgWidgets import QSvgWidget
from ..paths import *
from PyQt6.QtWidgets import (
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

class DescargasView(QWidget):
    modeloActivado = pyqtSignal(str)

    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.setObjectName("areaDescarga")
        self.tarjetasModelos = []

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        layout.addWidget(self.areaDescarga())

    # Contenedor la vista de Descargas.
    def areaDescarga(self) -> QWidget:
        scroll = QScrollArea()
        scroll.setObjectName("scrollDescarga")
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
        QScrollArea#scrollDescarga {
            background-color: transparent;
            border: none;
        }
        QWidget#lienzoDescarga {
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

        panel = QWidget()
        panel.setObjectName("lienzoDescarga")
        panelLayout = QVBoxLayout(panel)
        panelLayout.setContentsMargins(0, 0, 4, 0)
        panelLayout.setSpacing(14)

        panelLayout.addWidget(self.modelosInstalados())
        panelLayout.addWidget(self.nuevosModelos())
        panelLayout.addStretch()

        scroll.setWidget(panel)
        return scroll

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
        QWidget#cardModeloInstalado {
            background-color: rgba(20, 23, 28, 0.70);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 12px;
        }
        QWidget#cardModeloInstalado[activo="true"] {
            background-color: rgba(20, 23, 28, 0.88);
            border: 1px solid rgba(255, 255, 255, 0.30);
        }
        QLabel#lblNombreModelo {
            background-color: transparent;
            color: #FFFFFF;
            font-size: 12px;
            font-weight: 600;
            font-family: "JetBrains Mono", "Consolas", monospace;
        }
        QLabel#lblModeloActivo {
            background-color: rgba(255, 255, 255, 0.10);
            color: #6EE7B7;
            border-radius: 10px;
            padding: 2px 8px;
            font-size: 11px;
            font-weight: 500;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QLabel#lblDescModelo {
            background-color: transparent;
            color: #CFD7DC;
            font-size: 12px;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QPushButton#btnActivarModelo {
            background-color: rgba(255, 255, 255, 0.05);
            color: #FFFFFF;
            border: 1px solid rgba(255, 255, 255, 0.20);
            border-radius: 13px;
            padding: 6px 12px;
            font-size: 12px;
            font-weight: 500;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QPushButton#btnActivarModelo:hover {
            background-color: rgba(255, 255, 255, 0.15);
        }
        QPushButton#btnActivarModelo[activo="true"] {
            background-color: #FFFFFF;
            color: #0B0C0E;
            border: none;
            font-weight: 600;
        }
        """)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setSpacing(14)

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

        cabecera.addLayout(contCabInfo)
        cabecera.addStretch()

        gridModelos = QGridLayout()
        gridModelos.setSpacing(12)
        # Cuando esten implementados los moedelos se obtendran los datos y se guardaran en BD
        #  para que se muestren los datos de estos.
        # modelos_demo = [
        #     ("llama-3.2-3b-q4.gguf", "2.1 GB · Q4_K_M · Uso general equilibrado", True),
        #     ("qwen2.5-coder-1.5b", "1.1 GB · Q4_K_M · Especialista en Python", False),
        #     ("mistral-7b-instruct", "3.9 GB · Q4_K_M · Razonamiento largo", False),
        # ]

        self.tarjetasModelos.clear()
        # Cuando se tengan los modelos instalados, se mostraran por modelo y obviamente se activara el que
        # se utilizara.
        # for col, (nombre, desc, activo) in enumerate(modelos_demo):
        #     card = QWidget()
        #     card.setObjectName("cardModeloInstalado")
        #     card.setProperty("activo", activo)
        #     cardLay = QVBoxLayout(card)
        #     cardLay.setContentsMargins(14, 14, 14, 14)
        #     cardLay.setSpacing(10)
        #
        #     topRow = QHBoxLayout()
        #     lblNombre = QLabel(nombre)
        #     lblNombre.setObjectName("lblNombreModelo")
        #     lblBadge = QLabel("Activo")
        #     lblBadge.setObjectName("lblModeloActivo")
        #     lblBadge.setVisible(activo)
        #
        #     topRow.addWidget(lblNombre)
        #     topRow.addStretch()
        #     topRow.addWidget(lblBadge)
        #
        #     lblDesc = QLabel(desc)
        #     lblDesc.setObjectName("lblDescModelo")
        #     lblDesc.setWordWrap(True)
        #
        #     btnActivar = QPushButton("En uso" if activo else "Activar modelo")
        #     btnActivar.setObjectName("btnActivarModelo")
        #     btnActivar.setProperty("activo", activo)
        #
        #     cardLay.addLayout(topRow)
        #     cardLay.addWidget(lblDesc)
        #     cardLay.addStretch()
        #     cardLay.addWidget(btnActivar)
        #
        #     btnActivar.clicked.connect(lambda _, c=card, n=nombre: self.activarModelo(c, n))
        #     self.tarjetasModelos.append((card, lblBadge, btnActivar))
        #     gridModelos.addWidget(card, 0, col)

        panelLayout.addLayout(cabecera)
        panelLayout.addLayout(gridModelos)

        return panel

    def activarModelo(self, cardObjetivo: QWidget, nombreModelo: str = "") -> None:
        for card, badge, boton in self.tarjetasModelos:
            esActivo = card is cardObjetivo
            card.setProperty("activo", esActivo)
            badge.setVisible(esActivo)
            boton.setProperty("activo", esActivo)
            boton.setText("En uso" if esActivo else "Activar modelo")
            for w in (card, boton):
                w.style().unpolish(w)
                w.style().polish(w)
        if nombreModelo:
            self.modeloActivado.emit(nombreModelo)

    def nuevosModelos(self) -> QWidget:
        panel = QWidget()
        panel.setObjectName("nuevosModelos")
        panel.setContentsMargins(16, 16, 16, 16)
        panel.setStyleSheet("""
        QWidget#nuevosModelos {
            background-color: rgba(20, 23, 28, 0.90);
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
        QWidget#filaModeloDescarga {
            background-color: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.10);
            border-radius: 10px;
        }
        QLabel#lblNombreDescarga {
            background-color: transparent;
            color: #FFFFFF;
            font-size: 12px;
            font-weight: 600;
            font-family: "JetBrains Mono", "Consolas", monospace;
        }
        QLabel#lblDescDescarga {
            background-color: transparent;
            color: #CFD7DC;
            font-size: 12px;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QPushButton#btnDescargarModelo {
            background-color: #FFFFFF;
            color: #0B0C0E;
            border: none;
            border-radius: 14px;
            padding: 6px 16px;
            font-size: 12px;
            font-weight: 600;
            font-family: "Inter", "Segoe UI", sans-serif;
        }
        QPushButton#btnDescargarModelo:hover {
            background-color: #F4F6F8;
        }
        QPushButton#btnDescargarModelo[instalado="true"] {
            background-color: rgba(255, 255, 255, 0.10);
            color: #6EE7B7;
        }
        """)
        panelLayout = QVBoxLayout(panel)
        panelLayout.setSpacing(12)

        cabecera = QHBoxLayout()
        cabecera.setSpacing(12)

        icono = QSvgWidget(ruta_icono("cloud-download.svg"))
        icono.setObjectName("iconoDownload")
        icono.setFixedSize(26, 26)

        contCabInfo = QVBoxLayout()
        contCabInfo.setSpacing(2)

        lblTitCab = QLabel("Descargar nuevos modelos (GGUF)")
        lblTitCab.setObjectName("lblTitCab")
        lblSubCab = QLabel("Repositorio verificado para ejecución local en CPU o GPU")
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

        listaDescargas = QVBoxLayout()
        listaDescargas.setSpacing(8)

        # Modelos que se pueden descargar desde hugging face o ollama.
        # disponibles = [
        #     ("gemma-2-2b-it-q4.gguf", "1.6 GB · Respuestas rápidas y bajo consumo de RAM"),
        #     ("phi-3.5-mini-instruct-q4.gguf", "2.3 GB · Lógica estructurada y resúmenes técnicos"),
        #     ("deepseek-coder-6.7b-q4.gguf", "3.8 GB · Generación y depuración avanzada de Python"),
        # ]

        # Se recorreran los modelos que se obtienen de ollama o hugging face
        # for nombre, desc in disponibles:
        #     fila = QWidget()
        #     fila.setObjectName("filaModeloDescarga")
        #     filaLay = QHBoxLayout(fila)
        #     filaLay.setContentsMargins(14, 10, 14, 10)
        #
        #     infoLay = QVBoxLayout()
        #     infoLay.setSpacing(2)
        #     lblNom = QLabel(nombre)
        #     lblNom.setObjectName("lblNombreDescarga")
        #     lblDes = QLabel(desc)
        #     lblDes.setObjectName("lblDescDescarga")
        #     infoLay.addWidget(lblNom)
        #     infoLay.addWidget(lblDes)
        #
        #     btnDescargar = QPushButton("Descargar")
        #     btnDescargar.setObjectName("btnDescargarModelo")
        #     btnDescargar.setProperty("instalado", False)
        #     btnDescargar.clicked.connect(lambda _, b=btnDescargar: self.marcarInstalado(b))
        #
        #     filaLay.addLayout(infoLay)
        #     filaLay.addStretch()
        #     filaLay.addWidget(btnDescargar, alignment=Qt.AlignmentFlag.AlignVCenter)
        #     listaDescargas.addWidget(fila)

        # Guardamos todo en el layout principal.
        panelLayout.addLayout(cabecera)
        panelLayout.addLayout(listaDescargas)
        return panel

    def marcarInstalado(self, boton: QPushButton) -> None:
        boton.setText("Instalado")
        boton.setEnabled(False)
        boton.setProperty("instalado", True)
        boton.style().unpolish(boton)
        boton.style().polish(boton)