# Diseño de la solución

Completá cada sección. Son bullets y diagramas simples, no hace falta un documento largo.

## 1. Ingesta con Azure Data Factory

- ¿Cómo parametrizarías el framework de ingesta para una fuente nueva sin tocar código?
- ¿Cómo manejarías cargas incrementales y reintentos?
- ¿Cómo asegurarías que una ejecución repetida no duplique datos?
- ¿Cómo gestionarías credenciales (managed identity, Key Vault)?

## 2. Ingesta directa en Databricks

- ¿Por qué elegiste Autoloader, Structured Streaming o Spark Declarative Pipelines para este caso?
- ¿Qué cambiaría si los eventos llegaran cada segundo en vez de cada 15 minutos?

## 3. Silver y gold

- ¿Overwrite o MERGE incremental en silver? ¿Y en gold? ¿Por qué?
- ¿Qué reglas de calidad pondrías y qué pasa con los registros que las incumplen?

## 4. Capa de consumo (REST API)

- ¿Qué expondrías desde gold y con qué tecnología? (SQL Warehouse detrás de APIM, Azure Functions, Databricks Apps u otra.)
- ¿Cómo autenticarías y limitarías el consumo?

## 5. Supuestos y lo que dejaste fuera

- ¿Qué supuestos hiciste por falta de información?
- ¿Qué dejaste fuera a propósito y por qué?
