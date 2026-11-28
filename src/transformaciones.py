"""Transformaciones del caso.

- Las funciones marcadas con TODO son del candidato.
- Las funciones marcadas con HELPER vienen del equipo. Revisalas antes de usarlas:
  no todas están bien.
"""
from pyspark.sql import DataFrame, functions as F
from pyspark.sql.types import IntegerType, StringType, StructField, StructType

MONEDAS_VALIDAS = ["CRC", "USD"]
TIPOS_EVENTO_VALIDOS = ["pago_creado", "pago_aprobado", "pago_rechazado"]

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


def construir_gold(silver: DataFrame) -> DataFrame:
    """TODO candidato: agregado según contracts/gold_resumen.yaml."""
    raise NotImplementedError("TODO candidato")
