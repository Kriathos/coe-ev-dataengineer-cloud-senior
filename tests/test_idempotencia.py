from src.transformaciones import construir_gold, construir_silver


def test_silver_es_idempotente(bronce_muestra):
    primero = construir_silver(bronce_muestra).orderBy("event_id").collect()
    segundo = construir_silver(bronce_muestra).orderBy("event_id").collect()
    assert primero == segundo


def test_gold_es_idempotente(bronce_muestra):
    silver = construir_silver(bronce_muestra)
    orden = ["fecha", "merchant_id", "currency"]
    primero = construir_gold(silver).orderBy(*orden).collect()
    segundo = construir_gold(silver).orderBy(*orden).collect()
    assert primero == segundo
