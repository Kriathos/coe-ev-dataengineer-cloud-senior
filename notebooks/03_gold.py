# Databricks notebook source
# MAGIC %run ./00_setup

# COMMAND ----------

from src.transformaciones import construir_gold

silver = spark.table(TABLA_SILVER)

gold = construir_gold(silver)

# TODO candidato: escribir TABLA_GOLD de forma idempotente.
# Pista: MERGE sobre la clave primaria de contracts/gold_resumen.yaml.
