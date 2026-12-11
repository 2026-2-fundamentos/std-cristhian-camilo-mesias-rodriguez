import csv
import gzip


def _leer():
    with gzip.open("data/data.csv.gz", "rt", encoding="utf-8") as file:
        return list(csv.reader(file, delimiter="\t"))


def _metricas(texto):
    return [(k, int(v)) for k, v in (par.split(":") for par in texto.split(","))]


def pregunta_08():
    """
    Repita la pregunta 7, pero ahora cada lista de letras debe contener cada
    letra una sola vez y estar ordenada alfabéticamente. Retorne una lista de
    tuplas `(valor, letras)` ordenada por el valor.

    Ejemplo del formato de la respuesta:

        [(0, ["C"]), (1, ["B", "E"]), (2, ["A", "E"]), ...]
    """
    letras = {}
    for row in _leer():
        letras.setdefault(int(row[1]), set()).add(row[0])
    return [(k, sorted(v)) for k, v in sorted(letras.items())]
