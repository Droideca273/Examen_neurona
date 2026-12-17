import pytest

import casosTest.casos_test_neurona as casosTest
from src.create_neuron import create_neuron


@pytest.mark.una_entrada
def test_una_entrada():
    weights, bias = casosTest.una_entrada
    assert create_neuron(weights, bias) == [3, 1]