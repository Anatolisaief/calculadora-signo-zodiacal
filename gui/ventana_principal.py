from PySide6.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QLineEdit,
    QPushButton, QDateEdit, QMessageBox, QStackedWidget,
    QGridLayout, QFrame
)
from PySide6.QtCore import QDate, Qt
from pathlib import Path
from gui.signo_widget import SignoWidget
from logic.calculo_signo import calcular_signo
from data.signos import SIGNOS_INFO


class VentanaPrincipal(QWidget):
    def __init__(self):
        super().__init__()

        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setWindowTitle("Calculadora de signo zodiacal")
        self.resize(1000, 650)

        self.setObjectName("ventana_principal") #id para el widget

        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)

        # Contenedor que permite tener varias páginas en la misma ventana
        self.stack = QStackedWidget()
        layout.addWidget(self.stack)

        # --- PÁGINA 1: FORMULARIO ---

        self.pagina_formulario = QWidget()
        self.pagina_formulario.setObjectName("pagina_formulario") # id
        layout_formulario = QVBoxLayout()

        self.titulo = QLabel("Calcula tu signo zodiacal")
        self.titulo.setStyleSheet("font-size: 40px; font-weight: bold; margin-bottom: 90px; margin-top: 20px")
        self.titulo.setAlignment(Qt.AlignCenter)
        layout_formulario.addWidget(self.titulo)

        self.label_nombre = QLabel("Introduce tu nombre:")
        self.label_nombre.setStyleSheet("font-size: 18px;")
        self.input_nombre = QLineEdit()
        self.input_nombre.setMinimumHeight(40)
        self.input_nombre.setMaxLength(20)
        layout_formulario.addWidget(self.label_nombre)
        layout_formulario.addWidget(self.input_nombre)

        self.label_fecha = QLabel("Introduce tu fecha de nacimiento:")
        self.label_fecha.setStyleSheet("font-size: 18px;")
        self.input_fecha = QDateEdit()
        self.input_fecha.setMinimumHeight(40)
        self.input_fecha.setCalendarPopup(True)
        self.input_fecha.setDate(QDate.currentDate())
        layout_formulario.addWidget(self.label_fecha)
        layout_formulario.addWidget(self.input_fecha)

        self.boton_calcular = QPushButton("Calcular signo")
        self.boton_calcular.setMinimumHeight(45)
        self.boton_calcular.setStyleSheet("""
        font-size: 24px;
        font-weight: bold;
        margin-top: 90px;
        """)
        self.boton_calcular.clicked.connect(self.calcular)
        layout_formulario.addWidget(self.boton_calcular)

        self.pagina_formulario.setLayout(layout_formulario)

        # --- PÁGINA 2: RESULTADO ---
        self.pagina_resultado = QWidget()
        self.pagina_resultado.setObjectName("pagina_resultado")

        layout_resultado = QVBoxLayout()
        layout_resultado.setSpacing(15)

        self.label_saludo = QLabel("")
        self.label_saludo.setAlignment(Qt.AlignCenter)
        self.label_saludo.setStyleSheet("font-size: 24px;")
        layout_resultado.addWidget(self.label_saludo)

        self.label_signo = QLabel("")
        self.label_signo.setAlignment(Qt.AlignCenter)
        self.label_signo.setStyleSheet("font-size: 50px; font-weight: bold;")
        layout_resultado.addWidget(self.label_signo)

        # --- CARTA CENTRAL ---
        self.card_resultado = QWidget()
        self.card_resultado.setObjectName("card_resultado")

        layout_card = QGridLayout()
        layout_card.setContentsMargins(25, 25, 25, 25)
        layout_card.setHorizontalSpacing(30)
        layout_card.setVerticalSpacing(15)

        self.signo_widget = SignoWidget()
        # Añade el widget del signo en la fila 0, columna 0 del grid
        layout_card.addWidget(self.signo_widget, 0, 0)

        # Separador vertical
        self.linea_division = QFrame()
        self.linea_division.setFrameShape(QFrame.VLine) #Definir la forma de la línea
        self.linea_division.setFrameShadow(QFrame.Sunken)#Definir el estilo de la línea
        # Añade la línea separadora en la fila 0, columna 1 del grid
        layout_card.addWidget(self.linea_division, 0, 1)

        self.label_descripcion = QLabel("")
        # Permite que el texto largo se ajuste automáticamente a varias líneas
        self.label_descripcion.setWordWrap(True)
        # Alinea el texto a la izquierda y centrado verticalmente
        self.label_descripcion.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.label_descripcion.setStyleSheet("padding: 10px; line-height: 1.4;")
        # Coloca la descripción en la columna derecha del layout
        layout_card.addWidget(self.label_descripcion, 0, 2)

        self.card_resultado.setLayout(layout_card)

        layout_resultado.addWidget(self.card_resultado)

        self.boton_volver = QPushButton("Volver")
        self.boton_volver.setStyleSheet("font-size: 24px;")
        self.boton_volver.clicked.connect(self.volver)
        layout_resultado.addWidget(self.boton_volver)

        self.pagina_resultado.setLayout(layout_resultado)

        # Añadir páginas al stack
        self.stack.addWidget(self.pagina_formulario)
        self.stack.addWidget(self.pagina_resultado)

        self.setLayout(layout)

        # --- ESTILOS  ---
        ruta_fondo = Path(__file__).resolve().parent.parent / "assets" / "fondo_estrellas.png"
        ruta_fondo = ruta_fondo.as_posix()
        self.setStyleSheet(f"""
        #ventana_principal {{
            border-image: url({ruta_fondo}) 0 0 0 0 stretch stretch;
        }}

        QStackedWidget, #pagina_formulario, #pagina_resultado {{
            background: transparent;
        }}

        QLabel {{
            color: white;
            font-size: 16px;
            background: transparent;
        }}

        QLineEdit, QDateEdit {{
            background-color: rgba(30, 41, 59, 200);
            border: 1px solid #334155;
            border-radius: 6px;
            padding: 6px;
        }}

        QPushButton {{
            background-color: #483ac7;
            border-radius: 6px;
            padding: 8px;
            font-weight: bold;
        }}

        QPushButton:hover {{
            background-color: #5b4af7;
        }}

        """)

    # calcular el signo
    def calcular(self):
        nombre = self.input_nombre.text().strip()
        fecha = self.input_fecha.date()

        if not self.validar_nombre(nombre):
            QMessageBox.warning(
                self,
                "Error",
                "El nombre debe tener entre 2 y 20 caracteres."
            )
            return

        dia = fecha.day()
        mes = fecha.month()

        signo = calcular_signo(dia, mes)
        info = SIGNOS_INFO[signo]
        elemento = info["elemento"]
        modalidad = info["modalidad"]
        descripcion = info["descripcion"]
        imagen = info["imagen"]

        self.label_saludo.setText(f"Hola, {nombre}, tu signo zodiacal es:")
        self.label_signo.setText(signo)
        self.label_descripcion.setText(descripcion)

        self.signo_widget.mostrar_info(imagen, elemento, modalidad)

        self.card_resultado.setStyleSheet("""
        #card_resultado {
            background-color: rgba(255, 255, 255, 20);
            border: 2px solid rgba(255, 255, 255, 90);
            border-radius: 20px;
        }
        """)

        # Mostrar la página de resultado
        self.stack.setCurrentWidget(self.pagina_resultado)

    def volver(self):
        self.stack.setCurrentWidget(self.pagina_formulario)

    # Metodo estático para validar el nombre (usable también en tests)
    @staticmethod
    def validar_nombre(nombre):
        nombre = nombre.strip()

        if not nombre:
            return False

        if len(nombre) < 2:
            return False

        if len(nombre) > 20:
            return False

        return True