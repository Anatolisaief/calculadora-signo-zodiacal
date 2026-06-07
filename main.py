import sys

from PySide6.QtWidgets import QApplication
from gui.ventana_principal import VentanaPrincipal

if __name__ == "__main__":
    app = QApplication([])
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())