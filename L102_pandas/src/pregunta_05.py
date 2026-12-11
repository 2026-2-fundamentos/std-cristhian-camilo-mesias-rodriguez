import pandas as pd


def _tabla(nombre):
    return pd.read_csv(f"data/{nombre}.tsv", sep="\t")


def pregunta_05():
    """
    Usando `data/tbl0.tsv`, encuentre el valor máximo de la columna `c2` para
    cada categoría de la columna `c1`. Retorne una Serie de Pandas cuyo índice
    son las categorías, en orden alfabético, y cuyos valores son los máximos.

    Ejemplo del formato de la respuesta:

        c1
        A    9
        B    9
        C    9
        ...
    """
    return _tabla("tbl0").groupby("c1")["c2"].max()
