import sqlite3


def avisar_operaciones(conn: sqlite3.Connection, cuota_id: int, motivo: str) -> None:
    """Deja una alerta para que el equipo de Operaciones revise la cuota a mano."""
    with conn:
        conn.execute(
            "INSERT INTO alertas_operaciones (cuota_id, motivo) VALUES (?, ?)",
            (cuota_id, motivo),
        )
