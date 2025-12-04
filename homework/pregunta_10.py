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
    with open(data_path, newline="") as f:
        reader = csv.reader(f, delimiter="\t")
        return [row for row in reader]

def pregunta_10():
    
    """
    Retorne una lista de tuplas contengan por cada tupla, la letra de la
    columna 1 y la cantidad de elementos de las columnas 4 y 5.

    Rta/
    [('E', 3, 5),
     ('A', 3, 4),
     ...
     ('E', 2, 3),
     ('E', 3, 3)]


    """
    
    data = load_data()

    resultado = []

    for row in data:
        letra = row[0]

        # columna 4: elementos separados por comas
        col4 = row[3].split(',')
        n4 = len(col4)

        # columna 5: pares clave:valor también separados por comas
        col5 = row[4].split(',')
        n5 = len(col5)

        resultado.append((letra, n4, n5))

    return resultado

pregunta_10()