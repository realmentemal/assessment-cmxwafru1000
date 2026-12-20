import sqlite3
from datetime import date, datetime
from pathlib import Path

from app import datos_demo

ESQUEMA = Path(__file__).with_name("schema.sql")

# SQLite guarda las fechas como texto ISO. Con esto entran y salen como
# date/datetime, igual que con el driver de PostgreSQL.
sqlite3.register_adapter(date, date.isoformat)
sqlite3.register_converter("DATE", lambda valor: date.fromisoformat(valor.decode()))
sqlite3.register_converter("TIMESTAMP", lambda valor: datetime.fromisoformat(valor.decode()))


def conectar(path: str = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(path, detect_types=sqlite3.PARSE_DECLTYPES)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(ESQUEMA.read_text(encoding="utf-8"))
    return conn


def cargar_datos_demo(conn: sqlite3.Connection) -> None:
    with conn:
        conn.executemany(
            "INSERT INTO colegios (id, nombre, cuenta_toku, remitente, link_pago)"
            " VALUES (?, ?, ?, ?, ?)",
            datos_demo.COLEGIOS,
        )
        conn.executemany(
            "INSERT INTO apoderados (id, nombre, email) VALUES (?, ?, ?)",
            datos_demo.APODERADOS,
        )
        conn.executemany(
            "INSERT INTO alumnos (id, nombre, apoderado_id, colegio_id) VALUES (?, ?, ?, ?)",
            datos_demo.ALUMNOS,
        )
        conn.executemany(
            "INSERT INTO cuotas (id, alumno_id, periodo, monto_clp, vencimiento, estado,"
            " en_proceso_desde, motivo_rechazo) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            datos_demo.CUOTAS,
        )
