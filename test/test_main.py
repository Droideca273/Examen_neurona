import pytest
from create_neuron import create_neuron
from create_neuron import weighted_sum


@pytest.mark.forward
def test_single():
    assert weighted_sum(create_neuron([3], 1), [2]) == 7

@pytest.mark.forward
@pytest.mark.parametrize(
    "inputs, weights, bias, expected",
    [
        ([1, 2, 3], [0.5, 1, -1], 2, 1.5),
        ([2, -1], [-1, 3], 0, -5),
        ([1, 1], [1, 1], -2, 0)
    ]
)
def test_parametrized(inputs, weights, bias, expected):
    assert weighted_sum(create_neuron(weights, bias), inputs) == expected