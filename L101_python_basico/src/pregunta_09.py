import csv
import gzip


def _leer():
    with gzip.open("data/data.csv.gz", "rt", encoding="utf-8") as file:
        return list(csv.reader(file, delimiter="\t"))


def _metricas(texto):
    return [(k, int(v)) for k, v in (par.split(":") for par in texto.split(","))]


def pregunta_09():
    """
    Cuente cuántas veces aparece cada clave en la quinta columna (`metrics`)
    de todo el archivo. Retorne un diccionario `{clave: cantidad}` con las
    claves en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"aaa": 13, "bbb": 16, "ccc": 23, ...}
    """
    conteo = {}
    for row in _leer():
        for clave, _ in _metricas(row[4]):
            conteo[clave] = conteo.get(clave, 0) + 1
    return dict(sorted(conteo.items()))
