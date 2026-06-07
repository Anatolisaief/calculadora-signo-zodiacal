# Calculadora de Signo Zodiacal

## Descripción

Aplicación de escritorio desarrollada con **Python y PySide6** que permite calcular el **signo zodiacal** de una persona a partir de su fecha de nacimiento.

El usuario introduce su **nombre y fecha de nacimiento**, y la aplicación muestra:

- el signo zodiacal
- el elemento
- la modalidad
- una descripción del signo
- una imagen representativa

---
## Capturas de pantalla

<h3>Formulario principal</h3>

<img src="assets/formulario.png" width="500">

<h3>Resultado</h3>

<img src="assets/zodiac.png" width="500">

---
## Funcionalidades

- Formulario para introducir nombre y fecha de nacimiento.
- Validación del nombre (entre 2 y 20 caracteres).
- Cálculo automático del signo zodiacal.
- Pantalla de resultado con información del signo.
- Botón para volver al formulario y realizar otro cálculo.

---

## Tecnologías utilizadas

- Python
- PySide6
- Pytest
---

## Cómo ejecutar el programa


1. Instalar dependencias:

pip install -r requirements.txt

2. Ejecutar la aplicación:

python main.py


---
## Cómo ejecutar los tests

Ejecutar en la terminal:

pytest

---

## Estructura del proyecto

```text
ProyectoFinal
│
├─ assets
│   └─ imágenes de los signos zodiacales
│
├─ data
│   └─ signos.py
│      Contiene el diccionario con la información de cada signo
│
├─ gui
│   ├─ ventana_principal.py
│   │   Interfaz principal de la aplicación
│   │
│   └─ signo_widget.py
│       Componente personalizado que muestra la imagen, elemento y modalidad del signo
│
├─ logic
│   └─ calculo_signo.py
│       Función que calcula el signo zodiacal según la fecha
│
├─ tests
│   └─ test_app.py
│       Tests unitarios para validar la lógica de la aplicación
│
├─ main.py
│   Punto de entrada de la aplicación
│
├─ requirements.txt
│   Dependencias del proyecto (PySide6, pytest)
│
└─ README.md
    Documentación del proyecto
```