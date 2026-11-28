# Databricks notebook source
# MAGIC %run ./00_setup

# COMMAND ----------

# Solo lectura. La ingesta a bronce ya fue ejecutada por el job de ingesta.
bronce = spark.table(TABLA_BRONCE_A).unionByName(spark.table(TABLA_BRONCE_B))

display(bronce.limit(5))
display(bronce.groupBy("source_hub").count())
