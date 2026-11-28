from src.transformaciones import construir_silver


def test_una_fila_por_event_id(bronce_muestra):
    silver = construir_silver(bronce_muestra)
    assert silver.select("event_id").distinct().count() == silver.count()


def test_conserva_la_version_mas_reciente(bronce_muestra):
    silver = construir_silver(bronce_muestra).filter("event_id = 'e1'")
    assert silver.select("version").first()[0] == 2


def test_excluye_registros_invalidos(bronce_muestra):
    silver = construir_silver(bronce_muestra)
    assert silver.filter("event_id IN ('e2', 'e3')").count() == 0


def test_amount_es_decimal(bronce_muestra):
    silver = construir_silver(bronce_muestra)
    assert str(silver.schema["amount"].dataType).startswith("DecimalType")


def test_event_ts_es_utc(bronce_muestra):
    # El evento e1 llega con 15:00Z. Debe quedar a las 15:00 en UTC.
    # TODO candidato: confirmar cómo se compara con la zona de la sesión.
    silver = construir_silver(bronce_muestra).filter("event_id = 'e1'")
    assert silver.select("event_ts").first()[0].hour == 15
