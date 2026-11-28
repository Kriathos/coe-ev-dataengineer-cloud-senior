# Pipeline heredado. Funciona, pero no sigue el estándar del equipo.
# Objetivo de la parte de optimización: proponer mejoras con impacto estimado.

from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.getOrCreate()

bronce = (
    spark.table("prueba_ingesta.raw_data.hub_a_events")
    .unionByName(spark.table("prueba_ingesta.raw_data.hub_b_events"))
)

# Se lee todo el histórico en cada corrida
df = bronce.select(
    F.get_json_object("payload_raw", "$.event_id").alias("event_id"),
    F.get_json_object("payload_raw", "$.event_type").alias("event_type"),
    F.get_json_object("payload_raw", "$.event_ts").alias("event_ts"),
    F.get_json_object("payload_raw", "$.merchant_id").alias("merchant_id"),
    F.get_json_object("payload_raw", "$.amount").alias("amount"),
    F.get_json_object("payload_raw", "$.currency").alias("currency"),
    F.get_json_object("payload_raw", "$.version").cast("int").alias("version"),
)

comercios = spark.table("prueba_ingesta.raw_data.catalogo_comercios")

resultado = (
    df.join(comercios, "merchant_id", "left")
    .withColumn("amount", F.col("amount").cast("double"))
    .withColumn("fecha", F.to_date("event_ts"))
    .groupBy("fecha", "merchant_id", "currency")
    .agg(
        F.sum(F.when(F.col("event_type") == "pago_aprobado", F.col("amount"))).alias("monto_aprobado"),
        F.count(F.when(F.col("event_type") == "pago_aprobado", 1)).alias("cantidad_aprobados"),
        F.count(F.when(F.col("event_type") == "pago_rechazado", 1)).alias("cantidad_rechazados"),
    )
    .coalesce(1)
)

resultado.write.mode("overwrite").saveAsTable("prueba_ingesta.gold.resumen_legado")
print(resultado.count())
