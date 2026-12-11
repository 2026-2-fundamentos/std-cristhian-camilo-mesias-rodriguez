import pandas as pd


def _tabla(nombre):
    return pd.read_csv(f"data/{nombre}.tsv", sep="\t")


def pregunta_01():
    """
    ¿Cuántos registros tiene la tabla `data/tbl0.tsv`? Retorne la cantidad
    como un número entero.

    Ejemplo del formato de la respuesta:

        40
    """
    return len(_tabla("tbl0"))
