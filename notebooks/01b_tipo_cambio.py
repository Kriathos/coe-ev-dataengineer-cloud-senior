# Databricks notebook source
# MAGIC %run ./00_setup

# COMMAND ----------

from src.transformaciones import consultar_tipos_cambio

# TODO candidato: definir el rango de fechas a partir de bronce (no hardcodear).
# TODO candidato: decidir si la carga es incremental o completa, y justificarlo.
# TODO candidato: manejar errores de la API (timeouts, respuestas no exitosas, reintentos).
tipos = consultar_tipos_cambio(spark, "2026-11-01", "2026-11-28")

tipos.write.format("delta").mode("overwrite").saveAsTable(TABLA_TIPO_CAMBIO)
