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

def pregunta_09():
    
    """
    Retorne un diccionario que contenga la cantidad de registros en que
    aparece cada clave de la columna 5.

    Rta/
    {'aaa': 13,
     'bbb': 16,
     'ccc': 23,
     'ddd': 23,
     'eee': 15,
     'fff': 20,
     'ggg': 13,
     'hhh': 16,
     'iii': 18,
     'jjj': 18}}

    """
    
    data = load_data()

    conteo = defaultdict(int)

    for row in data:
        pares = row[4].split(",")
        for p in pares:
            clave, _ = p.split(":")
            conteo[clave] += 1

    return dict(sorted(conteo.items()))

pregunta_09()