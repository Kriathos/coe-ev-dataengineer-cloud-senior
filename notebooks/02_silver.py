# Databricks notebook source
# MAGIC %run ./00_setup

# COMMAND ----------

from src.transformaciones import construir_silver, validar_registros

bronce = spark.table(TABLA_BRONCE_A).unionByName(spark.table(TABLA_BRONCE_B))

# TODO candidato: construir silver y cuarentena.
# Decidí y justificá en 04_diseno.md si la escritura es overwrite o incremental (MERGE).

silver = construir_silver(bronce)

# TODO candidato: escribir TABLA_SILVER y TABLA_CUARENTENA.
# silver.write.format("delta").mode("overwrite").saveAsTable(TABLA_SILVER)
