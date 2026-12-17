import pytest

import casosTest.casos_test_neurona as casosTest
from create_neuron import create_neuron


@pytest.mark.varias_emtradas
@pytest.mark.parametrize(
    "entrada, resultado",
    [
        (casosTest.una_entrada,[3,1]),
    ],
)
def test_parametrized(entrada, resultado):
    assert create_neuron(entrada) == resultado