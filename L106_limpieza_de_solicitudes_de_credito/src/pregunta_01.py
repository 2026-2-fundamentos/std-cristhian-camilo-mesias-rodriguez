from pathlib import Path

import pandas as pd

TEXT_COLUMNS = [
    "sexo",
    "tipo_de_emprendimiento",
    "idea_negocio",
    "barrio",
    "línea_credito",
]


def _limpiar_texto(serie):
    return (
        serie.str.lower()
        .str.replace(r"[-_]", " ", regex=True)
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
    )


def _parsear_fechas(serie):
    fechas = pd.to_datetime(serie, format="%d/%m/%Y", errors="coerce")
    return fechas.fillna(pd.to_datetime(serie, format="%Y/%m/%d", errors="coerce"))


def pregunta_01():
    """
    El archivo `data/solicitudes_de_credito.csv.gz` contiene las solicitudes de
    un programa de crédito, pero llegó sucio: tiene una columna de índice que
    no pertenece a los datos, registros duplicados, registros incompletos y
    valores que representan lo mismo escritos de formas distintas en los
    campos de texto, las fechas, el estrato y el monto.

    Su tarea es limpiarlo y guardar el resultado en
    `submission/solicitudes_de_credito.csv`, usando punto y coma (`;`) como
    separador y sin el índice de Pandas.

    El archivo limpio debe cumplir lo siguiente:

    - Contiene solamente las nueve columnas `sexo`, `tipo_de_emprendimiento`,
      `idea_negocio`, `barrio`, `estrato`, `comuna_ciudadano`,
      `fecha_de_beneficio`, `monto_del_credito` y `línea_credito`, en ese
      orden.
    - Los campos de texto están en minúsculas y sus palabras separadas por
      espacios.
    - `estrato` y `monto_del_credito` son números enteros, sin símbolos ni
      separadores de miles.
    - Todas las fechas de `fecha_de_beneficio` usan un mismo formato, por
      ejemplo `AAAA-MM-DD`.
    - No hay registros incompletos. La única excepción es
      `comuna_ciudadano`: sus valores faltantes son parte de los datos
      originales y deben conservarse.
    - No hay registros duplicados.

    Ejemplo del formato del archivo:

        sexo;tipo_de_emprendimiento;idea_negocio;barrio;estrato;...
        femenino;comercio;almacen de ropa en;los cerros el vergel;2;...
        ...
    """

    df = pd.read_csv(
        "data/solicitudes_de_credito.csv.gz", sep=";", index_col=0, dtype=str
    )

    for columna in TEXT_COLUMNS:
        df[columna] = _limpiar_texto(df[columna])
    df[TEXT_COLUMNS] = df[TEXT_COLUMNS].replace("", pd.NA)

    df["estrato"] = pd.to_numeric(df["estrato"], errors="coerce").astype("Int64")
    df["comuna_ciudadano"] = pd.to_numeric(
        df["comuna_ciudadano"], errors="coerce"
    ).astype("Int64")

    df["monto_del_credito"] = (
        df["monto_del_credito"]
        .str.replace(r"\.00$", "", regex=True)
        .str.replace(r"[^0-9]", "", regex=True)
    )
    df["monto_del_credito"] = pd.to_numeric(
        df["monto_del_credito"], errors="coerce"
    ).astype("Int64")

    df["fecha_de_beneficio"] = _parsear_fechas(df["fecha_de_beneficio"]).dt.strftime(
        "%Y-%m-%d"
    )

    requeridas = [c for c in df.columns if c != "comuna_ciudadano"]
    df = df.dropna(subset=requeridas).drop_duplicates()

    salida = Path("submission/solicitudes_de_credito.csv")
    salida.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(salida, sep=";", index=False)
