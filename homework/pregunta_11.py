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

def pregunta_11():
    
    """
    Retorne un diccionario que contengan la suma de la columna 2 para cada
    letra de la columna 4, ordenadas alfabeticamente.

    Rta/
    {'a': 122, 'b': 49, 'c': 91, 'd': 73, 'e': 86, 'f': 134, 'g': 35}


    """
    
    data = load_data()

    acumulado = defaultdict(int)

    for row in data:
        valor = int(row[1])
        letras = row[3].split(",")

        for letra in letras:
            acumulado[letra] += valor

    return dict(sorted(acumulado.items()))

pregunta_11()