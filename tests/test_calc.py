"""Pruebas unitarias de la calculadora (pytest).

Se ejecutan en cada push y pull request desde GitHub Actions.
"""
import pytest

from calculadora import calc


# --- Operaciones básicas: casos parametrizados (una prueba, varios datos) ---
@pytest.mark.parametrize("a, b, esperado", [(2, 2, 4), (-1, 1, 0), (0, 0, 0)])
def test_sumar(a, b, esperado):
    assert calc.sumar(a, b) == esperado


def test_restar():
    assert calc.restar(5, 3) == 2


def test_multiplicar():
    assert calc.multiplicar(3, 4) == 12


def test_dividir():
    # Coma flotante: comparar con tolerancia, nunca con == exacto
    assert calc.dividir(1, 3) == pytest.approx(0.3333, abs=1e-4)


# --- Control de errores: la entrada inválida debe fallar ---
def test_dividir_por_cero():
    with pytest.raises(ZeroDivisionError):
        calc.dividir(1, 0)


@pytest.mark.parametrize("texto, esperado", [("4", 4), ("-1", -1), ("4.5", 4.5)])
def test_convertir_a_numero(texto, esperado):
    assert calc.convertir_a_numero(texto) == esperado


@pytest.mark.parametrize("invalido", ["", "s", None])
def test_convertir_a_numero_invalido(invalido):
    with pytest.raises(TypeError):
        calc.convertir_a_numero(invalido)


@pytest.mark.parametrize("a, b, esperado", [(2, 3, 8), (5, 0, 1), (3, 2, 9)])
def test_potencia(a, b, esperado):
    assert calc.potencia(a, b) == esperado
