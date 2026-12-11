from pathlib import Path

import numpy as np
import pandas as pd

DEADLINE_BUSINESS_DAYS = 15
CHANNELS = {
    "letter": "data/historical_requests_letter.csv.gz",
    "web": "data/historical_requests_web.csv.gz",
}
DAY_NAMES = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]


def _cargar():
    canales = []
    for canal, ruta in CHANNELS.items():
        df = pd.read_csv(ruta).drop_duplicates()
        df["channel"] = canal
        canales.append(df)
    df = pd.concat(canales, ignore_index=True)

    df["in_date"] = pd.to_datetime(df["in_date"])
    df["out_date"] = pd.to_datetime(df["out_date"])
    df["answered"] = df["out_date"].notna()

    respondidas = df["answered"]
    entrada = df.loc[respondidas, "in_date"].to_numpy(dtype="datetime64[D]")
    salida = df.loc[respondidas, "out_date"].to_numpy(dtype="datetime64[D]")
    df["calendar_days"] = (df["out_date"] - df["in_date"]).dt.days
    df["business_days"] = np.nan
    df.loc[respondidas, "business_days"] = np.busday_count(entrada + 1, salida + 1)
    df["on_time"] = df["answered"] & (df["business_days"] <= DEADLINE_BUSINESS_DAYS)
    df["year"] = df["in_date"].dt.year
    return df


def pregunta_01() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Una entidad pública recibe peticiones, quejas, reclamos y sugerencias
    (PQRS) por dos canales, la página web y las cartas, y la ley le da 15 días
    hábiles para responder cada una. Su tarea es medir si la entidad cumple
    ese plazo.

    Los archivos `data/historical_requests_web.csv.gz` y
    `data/historical_requests_letter.csv.gz` tienen una fila por solicitud
    recibida entre 2016 y 2021 por cada canal, con su identificador
    (`record_id`), la fecha de entrada (`in_date`), el día de la semana de
    entrada (`day_name`) y la fecha de respuesta (`out_date`). Si `out_date`
    está vacía, la solicitud todavía no ha sido respondida.

    Tenga en cuenta lo siguiente:

    - Algunas solicitudes aparecen repetidas: elimine las filas idénticas
      dentro de cada canal, para contar cada solicitud una sola vez. Las
      filas sin `record_id` son solicitudes válidas.
    - Llame `letter` al canal de las cartas y `web` al de la página web.
    - Los días hábiles de respuesta son los días de lunes a viernes
      posteriores a la fecha de entrada, hasta la fecha de respuesta
      incluida. Por ejemplo, una solicitud que entra un viernes y se responde
      el lunes siguiente tardó 1 día hábil. No considere los festivos.
    - Los días calendario de respuesta son la diferencia entre la fecha de
      respuesta y la de entrada.
    - Una solicitud cumple el plazo si fue respondida en 15 días hábiles o
      menos. Una solicitud pendiente no ha cumplido el plazo.
    - `on_time_rate` es la proporción de solicitudes que cumplen el plazo,
      sobre el total de solicitudes, incluidas las pendientes.
    - Las medianas de días se calculan solamente con las solicitudes
      respondidas.

    Genere tres archivos en `submission/`, sin el índice de Pandas y con las
    columnas en el orden indicado:

    1. `channel_summary.csv`, con una fila por canal, en orden alfabético:
       `channel`, `requests`, `answered`, `pending`,
       `median_business_days` y `on_time_rate`.

    2. `yearly_summary.csv`, con una fila por año de entrada y canal,
       ordenada por año y luego por canal: `year`, `channel`, `requests`,
       `pending` y `on_time_rate`.

    3. `entry_day_summary.csv`, con una fila por día de entrada, de lunes a
       domingo, con los dos canales juntos: `day_name`, `requests`,
       `median_calendar_days` y `median_business_days`.

    Observe en el tercer archivo cómo cambia la lectura del tiempo de
    respuesta según se cuenten días calendario o días hábiles.

    La función también debe retornar las tres tablas, en el mismo orden.

    Ejemplo del formato de `channel_summary.csv`:

        channel,requests,answered,pending,median_business_days,on_time_rate
        letter,28138,...
        ...
    """

    df = _cargar()

    channels = (
        df.groupby("channel")
        .agg(
            requests=("answered", "size"),
            answered=("answered", "sum"),
            median_business_days=("business_days", "median"),
            on_time_rate=("on_time", "mean"),
        )
        .reset_index()
        .sort_values("channel")
    )
    channels["pending"] = channels["requests"] - channels["answered"]
    channels = channels[
        [
            "channel",
            "requests",
            "answered",
            "pending",
            "median_business_days",
            "on_time_rate",
        ]
    ]

    yearly = (
        df.assign(pending=~df["answered"])
        .groupby(["year", "channel"])
        .agg(
            requests=("answered", "size"),
            pending=("pending", "sum"),
            on_time_rate=("on_time", "mean"),
        )
        .reset_index()
        .sort_values(["year", "channel"])
    )

    days = (
        df.groupby("day_name")
        .agg(
            requests=("answered", "size"),
            median_calendar_days=("calendar_days", "median"),
            median_business_days=("business_days", "median"),
        )
        .reindex(DAY_NAMES)
        .rename_axis("day_name")
        .reset_index()
    )

    for tabla in [channels, yearly]:
        tabla["on_time_rate"] = tabla["on_time_rate"].round(4)

    salida = Path("submission")
    salida.mkdir(parents=True, exist_ok=True)
    channels.to_csv(salida / "channel_summary.csv", index=False)
    yearly.to_csv(salida / "yearly_summary.csv", index=False)
    days.to_csv(salida / "entry_day_summary.csv", index=False)

    return channels, yearly, days
