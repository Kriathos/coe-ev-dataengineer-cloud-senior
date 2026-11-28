import json

import pytest
from pyspark.sql import SparkSession, functions as F


def _evento(event_id, version=1, amount="100.00", currency="CRC",
            event_type="pago_aprobado", merchant="M1",
            ts="2026-11-27T15:00:00Z"):
    return json.dumps({
        "event_id": event_id,
        "event_type": event_type,
        "event_ts": ts,
        "merchant_id": merchant,
        "amount": amount,
        "currency": currency,
        "version": version,
    })


@pytest.fixture(scope="session")
def spark():
    return (
        SparkSession.builder
        .master("local[2]")
        .appName("pruebas-ingesta")
        .getOrCreate()
    )


@pytest.fixture
def bronce_muestra(spark):
    """Bronce de ejemplo con duplicados, un monto negativo y una moneda inválida."""
    filas = [
        ("hub-a", 0, 10, _evento("e1", version=1)),
        ("hub-a", 0, 11, _evento("e1", version=2, amount="120.00")),
        ("hub-a", 1, 5, _evento("e2", amount="-5.00")),
        ("hub-b", 2, 7, _evento("e3", currency="EUR")),
        ("hub-b", 2, 8, _evento("e4", event_type="pago_rechazado", merchant="M2")),
        # Sábado: no hay tipo de cambio ese día, debe usarse el del viernes
        ("hub-a", 0, 12, _evento("e5", amount="1000.00", ts="2026-11-28T10:00:00Z")),
    ]
    return (
        spark.createDataFrame(filas, ["source_hub", "partition", "offset", "payload_raw"])
        .withColumn("ingested_at", F.current_timestamp())
    )


@pytest.fixture
def tipos_muestra(spark):
    """Tipos de cambio sintéticos CRC -> USD. Solo hay tasa para viernes 27 y martes 24.
    Los valores son ficticios."""
    return (
        spark.createDataFrame([("2026-11-27", 0.0020), ("2026-11-24", 0.0021)],
                              ["fecha", "tipo_cambio"])
        .withColumn("fecha", F.to_date("fecha"))
    )
