from src.transformaciones import construir_gold, construir_silver


def test_gold_tiene_columnas_del_contrato(bronce_muestra):
    gold = construir_gold(construir_silver(bronce_muestra))
    esperadas = {"fecha", "merchant_id", "currency", "monto_aprobado",
                 "cantidad_aprobados", "cantidad_rechazados"}
    assert esperadas.issubset(set(gold.columns))


def test_clave_primaria_unica(bronce_muestra):
    gold = construir_gold(construir_silver(bronce_muestra))
    total = gold.count()
    distintos = gold.select("fecha", "merchant_id", "currency").distinct().count()
    assert total == distintos


def test_totales_cuadran(bronce_muestra):
    # TODO candidato: reemplazar este placeholder por una validación real
    # que compare monto_aprobado contra la suma manual de silver.
    gold = construir_gold(construir_silver(bronce_muestra))
    assert gold.count() > 0
    assert True
