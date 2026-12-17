import pytest

import casosTest.casos_test_neurona as casosTest
from src.create_neuron import create_neuron


@pytest.mark.sesgo_negativo
def test_sesgo_negativo():
    weights, bias = casosTest.sesgo_negativo
    assert create_neuron(weights, bias) == [1, 1, -2]