"""Rebotes que informa el proveedor de correo."""

import logging
import sqlite3
from datetime import date

from app.alertas import avisar_operaciones
from app.calendario import dias_habiles_entre

log = logging.getLogger(__name__)

# El proveedor reintenta solo durante dos días hábiles. Después hay que
# pedirle al colegio un correo nuevo del apoderado.
DIAS_HABILES_DE_REINTENTO = 2


def registrar_rebote(conn: sqlite3.Connection, cuota_id: int, fecha_rebote: date, hoy: date) -> None:
    dias = dias_habiles_entre(fecha_rebote, hoy)
    if dias > DIAS_HABILES_DE_REINTENTO:
        avisar_operaciones(conn, cuota_id, f"El correo del apoderado rebota hace {dias} días hábiles")
    else:
        log.info("Rebote de la cuota %s: el proveedor lo reintenta", cuota_id)
