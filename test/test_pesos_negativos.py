import pytest

import casosTest.casos_test_neurona as casosTest
from src.create_neuron import create_neuron


@pytest.mark.pesos_negativos
def test_pesos_negativos():
    weights, bias = casosTest.pesos_negativos
    assert create_neuron(weights, bias) == [-1, 3, 0]