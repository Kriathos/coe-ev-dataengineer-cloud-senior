# Databricks notebook source
# Configuración compartida. Ya está lista: no la modifiques.

CATALOGO = "prueba_ingesta"
SCHEMA_BRONCE = "raw_data"
SCHEMA_SILVER = "silver"
SCHEMA_GOLD = "gold"

TABLA_BRONCE_A = f"{CATALOGO}.{SCHEMA_BRONCE}.hub_a_events"
TABLA_BRONCE_B = f"{CATALOGO}.{SCHEMA_BRONCE}.hub_b_events"
TABLA_TIPO_CAMBIO = f"{CATALOGO}.{SCHEMA_BRONCE}.tipo_cambio"
TABLA_SILVER = f"{CATALOGO}.{SCHEMA_SILVER}.pagos_eventos"
TABLA_CUARENTENA = f"{CATALOGO}.{SCHEMA_SILVER}.pagos_cuarentena"
TABLA_GOLD = f"{CATALOGO}.{SCHEMA_GOLD}.resumen_diario_comercio"

CHECKPOINTS = f"/Volumes/{CATALOGO}/{SCHEMA_BRONCE}/_checkpoints"

# Ruta del repo clonado en el workspace. Ajustá <tu-usuario> si hace falta.
REPO_ROOT = "/Workspace/Repos/<tu-usuario>/coe-ev-dataengineer-cloud-senior"

import sys
if REPO_ROOT not in sys.path:
    sys.path.append(REPO_ROOT)

spark.sql(f"USE CATALOG {CATALOGO}")
