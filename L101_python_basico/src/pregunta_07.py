import csv
import gzip


def _leer():
    with gzip.open("data/data.csv.gz", "rt", encoding="utf-8") as file:
        return list(csv.reader(file, delimiter="\t"))


def _metricas(texto):
    return [(k, int(v)) for k, v in (par.split(":") for par in texto.split(","))]


def pregunta_07():
    """
    Para cada valor distinto de la segunda columna (`value`), construya la
    lista de letras de la primera columna (`letter`) que aparecen con ese
    valor. Conserve las letras repetidas y el orden en que aparecen en el
    archivo. Retorne una lista de tuplas `(valor, letras)` ordenada por el
    valor.

    Ejemplo del formato de la respuesta:

        [(0, ["C"]), (1, ["E", "B", "E"]), (2, ["A", "E"]), ...]
    """
    letras = {}
    for row in _leer():
        letras.setdefault(int(row[1]), []).append(row[0])
    return sorted(letras.items())
