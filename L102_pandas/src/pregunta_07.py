import pandas as pd


def _tabla(nombre):
    return pd.read_csv(f"data/{nombre}.tsv", sep="\t")


def pregunta_07():
    """
    Usando `data/tbl0.tsv`, sume los valores de la columna `c2` para cada
    categoría de la columna `c1`. Retorne una Serie de Pandas cuyo índice son
    las categorías, en orden alfabético, y cuyos valores son las sumas.

    Ejemplo del formato de la respuesta:

        c1
        A    37
        B    36
        C    27
        ...
    """
    return _tabla("tbl0").groupby("c1")["c2"].sum()
