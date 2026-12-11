import csv
import gzip


def _leer():
    with gzip.open("data/data.csv.gz", "rt", encoding="utf-8") as file:
        return list(csv.reader(file, delimiter="\t"))


def _metricas(texto):
    return [(k, int(v)) for k, v in (par.split(":") for par in texto.split(","))]


def pregunta_05():
    """
    Para cada letra de la primera columna (`letter`), encuentre el valor
    máximo y el valor mínimo de la segunda columna (`value`). Retorne una lista
    de tuplas `(letra, máximo, mínimo)` ordenada alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 9, 2), ("B", 9, 1), ...]
    """
    valores = {}
    for row in _leer():
        valores.setdefault(row[0], []).append(int(row[1]))
    return [(k, max(v), min(v)) for k, v in sorted(valores.items())]
