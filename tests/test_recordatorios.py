from datetime import date, timedelta

import pytest

from app.recordatorios import REMITENTE_RED, recordatorios_para

FECHA = date(2026, 12, 1)


def de(apoderado, recordatorios):
    return [r for r in recordatorios if r["apoderado"] == apoderado]


# --- Ayudas para armar datos mínimos en cada test ---------------------------

def colegio(conn, id, nombre):
    conn.execute(
        "INSERT INTO colegios (id, nombre, cuenta_toku, remitente, link_pago) VALUES (?, ?, ?, ?, ?)",
        (id, nombre, f"tk-{id}", f"Colegio {nombre}", f"https://pagos.example/{id}"),
    )


def apoderado(conn, id, nombre):
    conn.execute(
        "INSERT INTO apoderados (id, nombre, email) VALUES (?, ?, ?)",
        (id, nombre, f"apoderado{id}@example.com"),
    )


def alumno_con_cuota(conn, id, apoderado_id, colegio_id, *, monto=100000,
                     vencimiento=FECHA, estado="pendiente"):
    """Crea un alumno con una cuota (id de la cuota = id del alumno)."""
    conn.execute(
        "INSERT INTO alumnos (id, nombre, apoderado_id, colegio_id) VALUES (?, ?, ?, ?)",
        (id, f"Alumno {id}", apoderado_id, colegio_id),
    )
    conn.execute(
        "INSERT INTO cuotas (id, alumno_id, periodo, monto_clp, vencimiento, estado)"
        " VALUES (?, ?, '2026-12', ?, ?, ?)",
        (id, id, monto, vencimiento, estado),
    )


@pytest.fixture
def un_colegio_y_un_apoderado(conn_vacia):
    colegio(conn_vacia, 1, "A")
    apoderado(conn_vacia, 1, "Ana")
    return conn_vacia


# --- Reglas: qué cuotas entran ----------------------------------------------

@pytest.mark.parametrize("estado, recibe", [
    ("pendiente", True),
    ("en_proceso", False),  # el cargo automático ya está en el banco
    ("anulada", False),
    ("pagada", False),
])
def test_solo_las_cuotas_pendientes_generan_recordatorio(un_colegio_y_un_apoderado, estado, recibe):
    conn = un_colegio_y_un_apoderado
    alumno_con_cuota(conn, 1, 1, 1, estado=estado)

    assert (len(recordatorios_para(conn, FECHA)) == 1) == recibe


@pytest.mark.parametrize("dias, recibe", [
    (3, True), (4, False),      # por vencer: hasta 3 días antes
    (-30, True), (-31, False),  # vencida: hasta 30 días después
])
def test_rango_de_fechas(un_colegio_y_un_apoderado, dias, recibe):
    conn = un_colegio_y_un_apoderado
    alumno_con_cuota(conn, 1, 1, 1, vencimiento=FECHA + timedelta(days=dias))

    assert (len(recordatorios_para(conn, FECHA)) == 1) == recibe


@pytest.mark.parametrize("dias, tipo", [(0, "por_vencer"), (-1, "vencida")])
def test_tipo_de_cuota(un_colegio_y_un_apoderado, dias, tipo):
    conn = un_colegio_y_un_apoderado
    alumno_con_cuota(conn, 1, 1, 1, vencimiento=FECHA + timedelta(days=dias))

    [recordatorio] = recordatorios_para(conn, FECHA)
    assert recordatorio["colegios"][0]["cuotas"][0]["tipo"] == tipo


def test_sin_cuotas_en_el_rango_no_hay_recordatorios(conn_vacia):
    assert recordatorios_para(conn_vacia, FECHA) == []


# --- Reglas: un correo por apoderado ----------------------------------------

def test_hijos_en_el_mismo_colegio_van_en_un_recordatorio(un_colegio_y_un_apoderado):
    conn = un_colegio_y_un_apoderado
    alumno_con_cuota(conn, 1, 1, 1, monto=100000)
    alumno_con_cuota(conn, 2, 1, 1, monto=50000)

    [recordatorio] = recordatorios_para(conn, FECHA)
    [bloque] = recordatorio["colegios"]
    assert recordatorio["remitente"] == "Colegio A"
    assert bloque["total_clp"] == 150000
    assert [c["alumno"] for c in bloque["cuotas"]] == ["Alumno 1", "Alumno 2"]


def test_hijos_en_varios_colegios_van_en_un_recordatorio_con_un_bloque_por_colegio(un_colegio_y_un_apoderado):
    conn = un_colegio_y_un_apoderado
    colegio(conn, 2, "B")
    alumno_con_cuota(conn, 1, 1, 1, monto=100000)
    alumno_con_cuota(conn, 2, 1, 2, monto=70000)

    [recordatorio] = recordatorios_para(conn, FECHA)
    assert recordatorio["remitente"] == REMITENTE_RED
    bloques = {b["colegio"]: b for b in recordatorio["colegios"]}
    assert bloques["A"]["link_pago"] == "https://pagos.example/1"
    assert bloques["A"]["total_clp"] == 100000
    assert bloques["B"]["link_pago"] == "https://pagos.example/2"
    assert bloques["B"]["total_clp"] == 70000


def test_cada_apoderado_recibe_solo_lo_suyo(un_colegio_y_un_apoderado):
    conn = un_colegio_y_un_apoderado
    apoderado(conn, 2, "Beto")
    alumno_con_cuota(conn, 1, 1, 1)
    alumno_con_cuota(conn, 2, 2, 1)

    recordatorios = recordatorios_para(conn, FECHA)
    assert [r["apoderado"] for r in recordatorios] == ["Ana", "Beto"]
    assert [c["alumno"] for c in de("Beto", recordatorios)[0]["colegios"][0]["cuotas"]] == ["Alumno 2"]


def test_hermano_con_cargo_en_proceso_no_aparece_en_el_recordatorio(un_colegio_y_un_apoderado):
    conn = un_colegio_y_un_apoderado
    alumno_con_cuota(conn, 1, 1, 1, estado="pendiente")
    alumno_con_cuota(conn, 2, 1, 1, estado="en_proceso")

    [recordatorio] = recordatorios_para(conn, FECHA)
    assert [c["alumno"] for c in recordatorio["colegios"][0]["cuotas"]] == ["Alumno 1"]


# --- Regresión: casos reales del reclamo y tests originales (datos de demo) --

def test_cuota_vencida_recibe_recordatorio(conn):
    recordatorios = de("Felipe Araya", recordatorios_para(conn, FECHA))

    assert len(recordatorios) == 1
    [bloque] = recordatorios[0]["colegios"]
    assert bloque["link_pago"] == "https://pagos.toku.example/cordillera-azul-puente-alto"
    assert [c["tipo"] for c in bloque["cuotas"]] == ["vencida"]


def test_cuota_pagada_no_recibe_recordatorio(conn):
    assert de("Sofía Herrera", recordatorios_para(conn, FECHA)) == []


def test_reclamo_rodrigo_soto_recibe_un_solo_correo(conn):
    # Tiene 3 hijos: dos en La Florida y una en Ñuñoa. Antes recibía 3 correos.
    [recordatorio] = de("Rodrigo Soto", recordatorios_para(conn, FECHA))

    bloques = {b["colegio"]: b for b in recordatorio["colegios"]}
    assert bloques["Cordillera Azul La Florida"]["total_clp"] == 185000 * 2
    assert bloques["Cordillera Azul Ñuñoa"]["total_clp"] == 210000


def test_reclamo_paula_munoz_no_recibe_recordatorio_con_cargo_en_proceso(conn):
    # Precondición: su cuota de diciembre sigue en_proceso y vence dentro del rango,
    # así el test no pasa sin probar nada si cambian los datos de demo.
    [cuota] = conn.execute(
        "SELECT c.estado, c.vencimiento FROM cuotas c"
        "  JOIN alumnos al ON al.id = c.alumno_id"
        "  JOIN apoderados ap ON ap.id = al.apoderado_id"
        " WHERE ap.nombre = 'Paula Muñoz' AND c.periodo = '2026-12'"
    ).fetchall()
    assert cuota["estado"] == "en_proceso"
    assert FECHA <= cuota["vencimiento"] <= FECHA + timedelta(days=3)

    assert de("Paula Muñoz", recordatorios_para(conn, FECHA)) == []
