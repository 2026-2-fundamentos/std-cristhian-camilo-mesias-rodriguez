import csv
import gzip


def _leer():
    with gzip.open("data/data.csv.gz", "rt", encoding="utf-8") as file:
        return list(csv.reader(file, delimiter="\t"))


def _metricas(texto):
    return [(k, int(v)) for k, v in (par.split(":") for par in texto.split(","))]


def pregunta_12():
    """
    Para cada letra de la primera columna (`letter`), sume todos los valores
    numéricos de los pares `clave:valor` de la quinta columna (`metrics`).
    Retorne un diccionario `{letra: suma}` con las letras en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"A": 177, "B": 187, "C": 114, ...}
    """
    suma = {}
    for row in _leer():
        total = sum(valor for _, valor in _metricas(row[4]))
        suma[row[0]] = suma.get(row[0], 0) + total
    return dict(sorted(suma.items()))
