# coe-ev-dataengineer-cloud-senior

Prueba para contratación de un Data Engineer Cloud Senior con experiencia en arquitectura cloud, multi ingesta, medalla de datos, data mesh y streaming.

## Objetivo

Tenés **60 minutos** para construir la capa **silver** y **gold** a partir de la capa **bronce** (`raw_data`) que ya está cargada desde dos hubs de eventos. Además, dejá por escrito tu diseño de ingesta con ADF y de la capa de consumo por API.

## Reglas

- Podés usar IA (Genie Code u otra). Lo que entregues tiene que poder explicarlo vos.
- No hay preguntas de aclaración durante la hora. Si algo es ambiguo, documentá tu supuesto en `notebooks/04_diseno.md`.
- Las reglas de negocio están en [`CONTEXTO.md`](CONTEXTO.md). Los contratos de datos están en [`contracts/`](contracts/).
- No intentes acceder a catálogos fuera de `prueba_ingesta`.

## Entregables

1. `src/transformaciones.py`: completar las funciones marcadas con `TODO`.
2. `notebooks/01b_tipo_cambio.py`: consumir la API de tipo de cambio de Frankfurter y guardar la tabla de tasas.
3. `notebooks/02_silver.py` y `notebooks/03_gold.py`: ejecutar y escribir las tablas, incluyendo `monto_aprobado_usd`.
3. `notebooks/04_diseno.md`: diseño de ingesta con ADF, capa de consumo y decisiones.
4. Un párrafo sobre lo que dejaste fuera a propósito y por qué.

Los tests se ejecutan con `pytest` (ver `requirements.txt`).

## Estructura

```
├── CONTEXTO.md                  # negocio, fuentes y reglas
├── contracts/                   # esquema del payload y contrato de gold
├── notebooks/                   # ejecución en Databricks
├── src/transformaciones.py      # lógica de transformación
├── tests/                       # pruebas automáticas
└── legacy/pipeline_legado.py    # pipeline heredado (para la parte de optimización)
```

## Ejecutar tests

```bash
pip install -r requirements.txt
pytest
```

Al inicio, las pruebas de silver y gold fallan a propósito hasta que completes las funciones `TODO`.
