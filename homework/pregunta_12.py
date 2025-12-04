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

def pregunta_12():
    
    """
    Genere un diccionario que contengan como clave la columna 1 y como valor
    la suma de los valores de la columna 5 sobre todo el archivo.

    Rta/
    {'A': 177, 'B': 187, 'C': 114, 'D': 136, 'E': 324}

    """
    
    data = load_data()

    suma_por_letra = defaultdict(int)

    for row in data:
        letra = row[0]
        pares = row[4].split(",")

        for p in pares:
            _, valor = p.split(":")
            suma_por_letra[letra] += int(valor)

    return dict(sorted(suma_por_letra.items()))

pregunta_12()