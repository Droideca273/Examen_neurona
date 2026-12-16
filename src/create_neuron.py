from casosTest.casosTestNeurona import una_entrada


def create_neuron (weights, bias):
    neuron = []
    for weight in weights:
        neuron.append(weight)  # noqa: PERF402
    neuron.append(bias)
    return neuron

def weighted_sum(neuron, inputs):
    result = 0
    for i in range(len(inputs)):
        result += inputs[i] * neuron[i]
    return result + neuron[-1]

assert create_neuron(una_entrada[0], una_entrada[1]) == [3, 1]