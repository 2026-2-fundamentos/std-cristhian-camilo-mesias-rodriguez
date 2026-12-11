import pandas as pd


def _tabla(nombre):
    return pd.read_csv(f"data/{nombre}.tsv", sep="\t")


def pregunta_06():
    """
    Usando `data/tbl1.tsv`, obtenga los valores distintos de la columna `c4`,
    conviértalos a mayúsculas y retórnelos como una lista ordenada
    alfabéticamente.

    Ejemplo del formato de la respuesta:

        ["A", "B", "C", "D", "E", "F", "G"]
    """
    return sorted(_tabla("tbl1")["c4"].str.upper().unique().tolist())
