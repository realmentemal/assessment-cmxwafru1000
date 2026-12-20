from datetime import date

from app.calendario import dias_habiles_entre, es_dia_habil


def test_semana_corrida():
    assert dias_habiles_entre(date(2026, 3, 2), date(2026, 3, 6)) == 4


def test_salta_fin_de_semana_y_feriados():
    # Jueves 17 de septiembre al lunes 21: el 18 y el 19 son feriados.
    assert dias_habiles_entre(date(2026, 9, 17), date(2026, 9, 21)) == 1


def test_es_dia_habil():
    assert es_dia_habil(date(2026, 5, 20))
    assert not es_dia_habil(date(2026, 5, 21))
    assert not es_dia_habil(date(2026, 5, 23))
