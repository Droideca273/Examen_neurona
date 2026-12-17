import pytest

import casosTest.casos_test_neurona as casosTest
from src.create_neuron import create_neuron


@pytest.mark.varias_entradas
@pytest.mark.parametrize(
    "entrada, resultado",
    [
        (casosTest.una_entrada, [3, 1]),
        (casosTest.varias_entradas, [0.5, 1, -1, 2]),
        (casosTest.pesos_negativos, [-1, 3, 0]),
        (casosTest.sesgo_negativo, [1, 1, -2]),
    ],
)
def test_varias_entradas(entrada, resultado):
    weights, bias = entrada
    assert create_neuron(weights, bias) == resultado
