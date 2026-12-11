from pathlib import Path
from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QPixmap, QColor, QPainterPath
from PyQt6.QtCore import Qt, QRectF


class ContenedorPrincipal(QWidget):
    EXTENSIONES_PERMITIDAS = {".png", ".jpg", ".jpeg"}

    def __init__(self, ruta_imagen: str, radio: int = 24, parent=None):
        """Inicializa el contenedor y carga la imagen de fondo si es válida."""
        super().__init__(parent)
        self.radio = radio
        self.setObjectName("contenedorPrincipal")
        self.fondo = QPixmap()
        self.cargarFondo(ruta_imagen)

    def cargarFondo(self, ruta_imagen: str):
        """Valida existencia y extensión de la imagen; si falla, deja el fondo vacío."""
        ruta = Path(ruta_imagen)
        if ruta.exists() and ruta.suffix.lower() in self.EXTENSIONES_PERMITIDAS:
            pixmap = QPixmap(str(ruta))

            # Verifica que Qt haya podido decodificar la imagen correctamente
            if not pixmap.isNull():
                self.fondo = pixmap
                self.update()  # Solicita redibujar el widget con la nueva imagen
                return

        self.fondo = QPixmap()
        self.update()

    def paintEvent(self, event):
        """Pinta el color base y, si existe, la imagen escalada y centrada."""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        path = QPainterPath()
        rect = QRectF(self.rect())
        path.addRoundedRect(rect, self.radio, self.radio)
        painter.setClipPath(path)

        # Color de respaldo por si no hay imagen o mientras se cubre el área
        painter.fillRect(self.rect(), QColor("#161814"))

        if not self.fondo.isNull():
            # Escala llenando el widget sin deformar proporciones y con bordes suaves
            escalada = self.fondo.scaled(
                self.size(),
                Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                Qt.TransformationMode.SmoothTransformation,
            )

            # División entera (//) para centrar con coordenadas en píxeles (int)
            x = (self.width() - escalada.width()) // 2
            y = (self.height() - escalada.height()) // 2

            painter.drawPixmap(x, y, escalada)

        super().paintEvent(event)