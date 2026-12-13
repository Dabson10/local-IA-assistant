from pathlib import Path

# tomamos la ruta de esta hoja.
UI_DIR = Path(__file__).resolve().parent

BASE_DIR = UI_DIR.parent
# Ahora accedemos a la carpeta assets
ASSETS_DIR =BASE_DIR / "assets"
# Dentro de la carpeta assets entramos a cada carpeta.
ICONS_DIR = ASSETS_DIR / "icons"
IMAGE_DIR = ASSETS_DIR / "image"
FONTS_DIR = ASSETS_DIR / "fonts"

#Las siguientes funciones son para combinar el nombre del compoenente a usar
# y solo le asignamos la ruta.
def ruta_icono(icono: str) -> str:
    return str(ICONS_DIR / icono)

def ruta_imagen(fondo: str) -> str:
    return str(IMAGE_DIR / fondo)

def ruta_fonts(fondo: str) -> str:
    return str(FONTS_DIR / fondo)
