import pandas as pd


def _tabla(nombre):
    return pd.read_csv(f"data/{nombre}.tsv", sep="\t")


def pregunta_02():
    """
    ¿Cuántas columnas tiene la tabla `data/tbl0.tsv`? Retorne la cantidad
    como un número entero.

    Ejemplo del formato de la respuesta:

        4
    """
    return _tabla("tbl0").shape[1]
