from src.transformaciones import construir_silver, convertir_a_usd


def test_fin_de_semana_usa_tipo_del_viernes(bronce_muestra, tipos_muestra):
    # e5 ocurre sábado 28. Debe convertirse con la tasa del viernes 27 (0.0020).
    convertido = convertir_a_usd(construir_silver(bronce_muestra), tipos_muestra)
    fila = convertido.filter("event_id = 'e5'").select("monto_usd").first()
    assert fila is not None
    assert fila[0] is not None
    assert abs(fila[0] - 1000.00 * 0.0020) < 1e-6


def test_monto_usd_no_nulo_para_crc(bronce_muestra, tipos_muestra):
    convertido = convertir_a_usd(construir_silver(bronce_muestra), tipos_muestra)
    nulos = convertido.filter("currency = 'CRC' AND monto_usd IS NULL").count()
    assert nulos == 0
