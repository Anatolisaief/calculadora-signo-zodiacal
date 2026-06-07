from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

# Widget personalizado que muestra la información visual del signo zodiacal:
# imagen del signo, elemento y modalidad

class SignoWidget(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()
        layout.setSpacing(12)

        self.imagen = QLabel()
        self.imagen.setAlignment(Qt.AlignCenter)

        self.label_elemento = QLabel("")
        self.label_elemento.setAlignment(Qt.AlignCenter)

        self.label_modalidad = QLabel("")
        self.label_modalidad.setAlignment(Qt.AlignCenter)

        layout.addWidget(self.imagen)
        layout.addWidget(self.label_elemento)
        layout.addWidget(self.label_modalidad)

        self.setLayout(layout)

    def mostrar_info(self, ruta_imagen, elemento, modalidad):
        pixmap = QPixmap(ruta_imagen)# Cargar la imagen del signo

        if not pixmap.isNull(): #Comprobar que la imagen existe antes de mostrarla
            # Escalar la imagen manteniendo proporciones
            pixmap = pixmap.scaled(
                260, 260,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            # Mostrar la imagen en el QLabel
            self.imagen.setPixmap(pixmap)
        else:
            self.imagen.setText("Imagen no disponible")

        self.label_elemento.setText(f"Elemento: {elemento}")
        self.label_modalidad.setText(f"Modalidad: {modalidad}")