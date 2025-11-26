"""
Script principal para ejecutar el Detector de Emociones
"""
import sys
from pathlib import Path

# Agregar la carpeta src al path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

from Ventana import VentanaEmociones

if __name__ == "__main__":
    app = VentanaEmociones()
    app.ejecutar()
