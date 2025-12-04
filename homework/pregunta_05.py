"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""

import csv
from collections import defaultdict

data_path = "files/input/data.csv"

def load_data():
    with open(data_path, newline='') as f:
        reader = csv.reader(f, delimiter='\t')
        return [row for row in reader]

def pregunta_05():
    
    """
    Retorne una lista de tuplas con el valor maximo y minimo de la columna 2
    por cada letra de la columa 1.

    Rta/
    [('A', 9, 2), ('B', 9, 1), ('C', 9, 0), ('D', 8, 3), ('E', 9, 1)]

    """
    
    data = load_data()

    valores = defaultdict(list)

    for row in data:
        letra = row[0]
        numero = int(row[1])
        valores[letra].append(numero)

    resultado = []
    for letra in sorted(valores.keys()):
        maximo = max(valores[letra])
        minimo = min(valores[letra])
        resultado.append((letra, maximo, minimo))

    return resultado

pregunta_05()