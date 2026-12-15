def create_neuron (weights, bias):
    neuron = []

    neuron.append(weights)
    neuron.append(bias)

    return neuron

def weighted_sum(neuron, inputs):
    c_index = 0
    result = 0

    for element in inputs:
        result += element * neuron[0][c_index]
        c_index += 1

    return result + neuron[1]