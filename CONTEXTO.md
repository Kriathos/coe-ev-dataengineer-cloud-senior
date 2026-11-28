# Contexto del caso

## Negocio

Un procesador de pagos recibe eventos de transacciones de comercios desde dos hubs de eventos, `hub-a` y `hub-b`. Los eventos ya fueron ingeridos a bronce (`prueba_ingesta.raw_data.hub_a_events` y `prueba_ingesta.raw_data.hub_b_events`). Hay también una tabla de referencia `prueba_ingesta.raw_data.catalogo_comercios` con los comercios activos.

Tu trabajo es construir:

- **Silver:** `prueba_ingesta.silver.pagos_eventos`, eventos tipados, deduplicados y válidos.
- **Cuarentena:** `prueba_ingesta.silver.pagos_cuarentena`, eventos que no cumplen las reglas, con la columna `motivo_rechazo`.
- **Gold:** `prueba_ingesta.gold.resumen_diario_comercio`, según [`contracts/gold_resumen.yaml`](contracts/gold_resumen.yaml).

## Fuentes

| Hub | Moneda habitual | Descripción |
|---|---|---|
| `hub-a` | CRC | Pagos de comercios en colones |
| `hub-b` | USD | Pagos de comercios en dólares |

Ambos hubs usan el mismo payload. Ver [`contracts/hub_payload.schema.json`](contracts/hub_payload.schema.json).

### Fuente de tipo de cambio

Para dolarizar los montos en colones, se consume la API de tipos de cambio de Frankfurter (`https://api.frankfurter.dev/v2/rates`), con `base=CRC` y `quotes=USD`. No requiere key. Devuelve tasas de referencia diarias (no compra ni venta), y no publica tasas en fines de semana ni feriados. Los datos se guardan en `prueba_ingesta.raw_data.tipo_cambio`.

En bronce, cada fila trae el JSON original en `payload_raw` y metadata de ingesta: `source_hub`, `partition`, `offset`, `ingested_at`.

## Reglas de negocio

1. `event_id` identifica un evento, pero puede llegar repetido. Si hay varias versiones del mismo `event_id`, conservá la de mayor `version`.
2. `amount` es un decimal con dos posiciones, siempre mayor que cero.
3. `currency` debe ser `CRC` o `USD`.
4. `event_ts` viene en UTC. Guardalo como timestamp en UTC, sin convertirlo a hora local.
5. `event_type` válido: `pago_creado`, `pago_aprobado`, `pago_rechazado`.
6. Un evento que no cumpla alguna regla va a cuarentena con su motivo. No se descarta en silencio.
7. En gold, `monto_aprobado` suma solo los eventos cuyo tipo final es `pago_aprobado`, usando la versión vigente de cada evento.
8. `monto_usd` es el `amount` en USD. Los eventos en USD no cambian. Los eventos en CRC se multiplican por el tipo de cambio de la fecha del evento (UTC). Si esa fecha no tiene tasa (fin de semana o feriado), se usa la última tasa disponible anterior.
9. En gold, `monto_aprobado_usd` es la suma de `monto_usd` de los pagos aprobados.

## Glosario

- **Bronce:** datos crudos, tal como llegaron de la fuente.
- **Silver:** datos limpios, tipados, deduplicados y validados.
- **Gold:** agregados listos para consumo.
- **Cuarentena:** registros inválidos, guardados con el motivo del rechazo.
- **Idempotente:** correr la misma transformación dos veces produce el mismo resultado.
