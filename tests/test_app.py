import pytest

from gui.ventana_principal import VentanaPrincipal
from logic.calculo_signo import calcular_signo


def test_nombre_valido():
    assert VentanaPrincipal.validar_nombre("   Nombre   ") is True


def test_nombre_vacio():
    assert VentanaPrincipal.validar_nombre("") is False


def test_nombre_con_espacios():
    assert VentanaPrincipal.validar_nombre("   ") is False


def test_nombre_demasiado_corto():
    assert VentanaPrincipal.validar_nombre("A") is False


def test_nombre_demasiado_largo():
    assert VentanaPrincipal.validar_nombre("dwadawdwadwafokefijskfneawaewaee") is False


def test_escorpio():
    assert calcular_signo(1, 11) == "Escorpio"

def test_leo():
    assert calcular_signo(5, 8) == "Leo"

def test_cambio_capricornio_acuario():
    assert calcular_signo(19, 1) == "Capricornio"
    assert calcular_signo(20, 1) == "Acuario"


# Fixture que prepara varios casos de prueba para comprobar el cálculo de signos
@pytest.fixture
def fechas_signos():
    return [
        (25, 3, "Aries"),
        (15, 5, "Tauro"),
        (10, 6, "Géminis"),
        (2, 12, "Sagitario")
    ]

# Test que verifica el cálculo del signo para varias fechas usando el fixture
def test_calculo_varios_signos(fechas_signos):
    for dia, mes, signo in fechas_signos:
        assert calcular_signo(dia, mes) == signo