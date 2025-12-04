"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""


def pregunta_02():
    """
    Retorne la cantidad de registros por cada letra de la primera columna como
    la lista de tuplas (letra, cantidad), ordendas alfabéticamente.

    Rta/
    [('A', 8), ('B', 7), ('C', 5), ('D', 6), ('E', 14)]

    """
    mapper_seq =mapper("files/input/data.csv")
    reducer_seq = reducer(mapper_seq)
    
    return reducer_seq

def mapper(file):
    sequence = []
    with open(file, "r", encoding="utf-8") as f:
        for line in f:
            reg = line.strip().split()
            sequence.append((reg[0],1))
    return sequence

def reducer(sequence):
    result = []
    for key, value in sequence:
        if result and any(x[0] == key for x in result):
            for i, j in enumerate(result):
                if j[0] == key:
                    result[i] = (key,result[i][1] + value)
        else:
            result.append((key,value))
    return sorted(result)

pregunta_02()