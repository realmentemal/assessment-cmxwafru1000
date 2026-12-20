from datetime import date

from app.recordatorios import recordatorios_para

FECHA = date(2026, 12, 1)


def de(apoderado, recordatorios):
    return [r for r in recordatorios if r["apoderado"] == apoderado]


def test_cuota_vencida_recibe_recordatorio(conn):
    recordatorios = de("Felipe Araya", recordatorios_para(conn, FECHA))

    assert len(recordatorios) == 1
    assert recordatorios[0]["tipo"] == "vencida"
    assert recordatorios[0]["link_pago"] == "https://pagos.toku.example/cordillera-azul-puente-alto"


def test_cuota_pagada_no_recibe_recordatorio(conn):
    assert de("Sofía Herrera", recordatorios_para(conn, FECHA)) == []
