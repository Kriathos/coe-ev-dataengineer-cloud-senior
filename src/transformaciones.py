"""Transformaciones del caso.

- Las funciones marcadas con TODO son del candidato.
- Las funciones marcadas con HELPER vienen del equipo. Revisalas antes de usarlas:
  no todas están bien.
"""
import requests
from pyspark.sql import DataFrame, SparkSession, functions as F
from pyspark.sql.types import IntegerType, StringType, StructField, StructType

MONEDAS_VALIDAS = ["CRC", "USD"]
TIPOS_EVENTO_VALIDOS = ["pago_creado", "pago_aprobado", "pago_rechazado"]

FRANKFURTER_URL = "https://api.frankfurter.dev/v2/rates"

ESQUEMA_PAYLOAD = StructType([
    StructField("event_id", StringType(), True),
    StructField("event_type", StringType(), True),
    StructField("event_ts", StringType(), True),
    StructField("merchant_id", StringType(), True),
    StructField("amount", StringType(), True),
    StructField("currency", StringType(), True),
    StructField("version", IntegerType(), True),
])


def parsear_payload(bronce: DataFrame) -> DataFrame:
    """HELPER: convierte payload_raw (JSON) en columnas tipadas."""
    return (
        bronce
        .withColumn("p", F.from_json("payload_raw", ESQUEMA_PAYLOAD))
        .select("p.*", "source_hub", "partition", "offset", "ingested_at")
    )


def convertir_ts_utc(df: DataFrame) -> DataFrame:
    """HELPER: convierte event_ts a timestamp."""
    return df.withColumn(
        "event_ts",
        F.from_utc_timestamp(F.to_timestamp("event_ts"), "America/Costa_Rica"),
    )


def normalizar_monto(df: DataFrame) -> DataFrame:
    """HELPER: convierte amount a número para poder sumarlo."""
    return df.withColumn("amount", F.col("amount").cast("double"))


def deduplicar_por_event_id(df: DataFrame) -> DataFrame:
    """HELPER: deja un único registro por evento."""
    return df.dropDuplicates(["merchant_id"])


def consultar_tipos_cambio(spark: SparkSession, desde: str, hasta: str) -> DataFrame:
    """HELPER: consulta la API de Frankfurter y devuelve el tipo de cambio CRC -> USD.

    Devuelve columnas: fecha (date), tipo_cambio (double). El tipo de cambio es
    la cantidad de USD por cada colón. No hay tasa en fines de semana ni feriados.
    """
    respuesta = requests.get(
        FRANKFURTER_URL,
        params={"base": "CRC", "quotes": "USD", "from": desde, "to": hasta},
        timeout=30,
    )
    respuesta.raise_for_status()
    filas = [(r["date"], float(r["rate"])) for r in respuesta.json()]
    return (
        spark.createDataFrame(filas, ["fecha", "tipo_cambio"])
        .withColumn("fecha", F.to_date("fecha"))
    )


def convertir_a_usd(silver: DataFrame, tipos: DataFrame) -> DataFrame:
    """HELPER: agrega monto_usd usando el tipo de cambio de la fecha del evento."""
    tc = tipos.select("fecha", "tipo_cambio")
    return (
        silver
        .withColumn("fecha", F.to_date("event_ts"))
        .join(tc, "fecha", "left")
        .withColumn(
            "monto_usd",
            F.when(F.col("currency") == "USD", F.col("amount"))
             .otherwise(F.col("amount") * F.col("tipo_cambio")),
        )
        .drop("tipo_cambio")
    )


def validar_registros(df: DataFrame) -> tuple[DataFrame, DataFrame]:
    """TODO candidato: separar registros válidos y cuarentena según CONTEXTO.md.

    Devuelve (validos, cuarentena). La cuarentena debe incluir una columna
    `motivo_rechazo` con el motivo de cada registro rechazado.
    """
    raise NotImplementedError("TODO candidato")


def construir_silver(bronce: DataFrame) -> DataFrame:
    """TODO candidato: parseo, tipado, deduplicación por versión y validación.

    Devuelve solo los registros válidos, con el esquema de silver.
    """
    raise NotImplementedError("TODO candidato")


def tipo_de_cambio_vigente(fechas: DataFrame, tipos: DataFrame) -> DataFrame:
    """TODO candidato: para cada fecha, usar el último tipo de cambio disponible
    en o antes de esa fecha (fines de semana y feriados). Reemplazá el uso exacto
    por fecha de convertir_a_usd, o justificá por qué no hace falta.
    """
    raise NotImplementedError("TODO candidato")


def construir_gold(silver: DataFrame) -> DataFrame:
    """TODO candidato: agregado según contracts/gold_resumen.yaml.

    Incluye monto_aprobado_usd, convertido con el tipo de cambio vigente.
    """
    raise NotImplementedError("TODO candidato")
