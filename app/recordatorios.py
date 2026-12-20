"""Recordatorios de pago que reciben los apoderados por correo."""

import sqlite3
from datetime import date, timedelta

AVISO_PREVIO = timedelta(days=3)
ATRASO_MAXIMO = timedelta(days=30)

# Remitente del correo cuando el apoderado tiene hijos en más de un colegio.
# La red no tiene cuenta propia en Toku: es solo el nombre que ve el apoderado.
REMITENTE_RED = "Colegios Cordillera Azul"

CONSULTA = """
    SELECT c.id AS cuota_id,
           ap.id AS apoderado_id,
           ap.nombre AS apoderado,
           ap.email,
           al.nombre AS alumno,
           co.id AS colegio_id,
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
     WHERE c.estado = 'pendiente'
       AND c.vencimiento BETWEEN ? AND ?
     ORDER BY ap.nombre, co.nombre, c.vencimiento, al.nombre
"""


def recordatorios_para(conn: sqlite3.Connection, fecha: date) -> list[dict]:
    """Recordatorios que salen en `fecha`: uno por apoderado, con sus cuotas
    agrupadas por colegio. Entran las cuotas pendientes que vencen en los
    próximos tres días o que llevan entre 1 y 30 días vencidas.

    No entran las cuotas en_proceso (el cargo automático ya se mandó al banco
    y esperamos su respuesta: si lo rechaza, vuelve a pendiente) ni las anuladas."""
    filas = conn.execute(CONSULTA, (fecha - ATRASO_MAXIMO, fecha + AVISO_PREVIO))

    # Cada fila es una cuota. Se agrupan en un recordatorio por apoderado y,
    # dentro de él, en un bloque por colegio (cada colegio es una cuenta Toku
    # con su propio link de pago).
    recordatorios: dict[int, dict] = {}
    for fila in filas:
        # setdefault crea el recordatorio la primera vez que aparece el
        # apoderado; las siguientes veces devuelve el mismo.
        recordatorio = recordatorios.setdefault(fila["apoderado_id"], {
            "apoderado": fila["apoderado"],
            "email": fila["email"],
            "colegios": {},
        })
        # Lo mismo por colegio, dentro del recordatorio del apoderado.
        colegio = recordatorio["colegios"].setdefault(fila["colegio_id"], {
            "colegio": fila["colegio"],
            "remitente": fila["remitente"],
            "link_pago": fila["link_pago"],
            "total_clp": 0,
            "cuotas": [],
        })
        # El total es lo que el apoderado debe pagar en ese colegio.
        colegio["total_clp"] += fila["monto_clp"]
        colegio["cuotas"].append({
            "cuota_id": fila["cuota_id"],
            "alumno": fila["alumno"],
            "periodo": fila["periodo"],
            "monto_clp": fila["monto_clp"],
            "vencimiento": fila["vencimiento"],
            "tipo": "por_vencer" if fila["vencimiento"] >= fecha else "vencida",
        })

    # Los diccionarios por id solo servían para agrupar: se devuelven listas.
    # Remitente: el del colegio si todo es de uno; el de la red si son varios.
    resultado = []
    for recordatorio in recordatorios.values():
        colegios = list(recordatorio["colegios"].values())
        recordatorio["colegios"] = colegios
        recordatorio["remitente"] = colegios[0]["remitente"] if len(colegios) == 1 else REMITENTE_RED
        resultado.append(recordatorio)
    return resultado
