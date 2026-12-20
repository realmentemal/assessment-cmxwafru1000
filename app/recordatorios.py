"""Recordatorios de pago que reciben los apoderados por correo."""

import sqlite3
from datetime import date, timedelta

AVISO_PREVIO = timedelta(days=3)
ATRASO_MAXIMO = timedelta(days=30)

CONSULTA = """
    SELECT c.id AS cuota_id,
           ap.nombre AS apoderado,
           ap.email,
           al.nombre AS alumno,
           co.nombre AS colegio,
           co.remitente,
           co.link_pago,
           c.periodo,
           c.monto_clp,
           c.vencimiento
      FROM cuotas c
      JOIN alumnos al ON al.id = c.alumno_id
      JOIN apoderados ap ON ap.id = al.apoderado_id
      JOIN colegios co ON co.id = al.colegio_id
     WHERE c.estado != 'pagada'
       AND c.vencimiento BETWEEN ? AND ?
     ORDER BY ap.nombre, c.vencimiento, al.nombre
"""


def recordatorios_para(conn: sqlite3.Connection, fecha: date) -> list[dict]:
    """Recordatorios que salen en `fecha`: cuotas que vencen en los próximos
    tres días o que llevan entre 1 y 30 días vencidas."""
    filas = conn.execute(CONSULTA, (fecha - ATRASO_MAXIMO, fecha + AVISO_PREVIO))
    return [
        {**dict(fila), "tipo": "por_vencer" if fila["vencimiento"] >= fecha else "vencida"}
        for fila in filas
    ]
