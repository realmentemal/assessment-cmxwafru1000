from datetime import date

from fastapi import FastAPI

from app.db import cargar_datos_demo, conectar
from app.recordatorios import recordatorios_para

app = FastAPI(title="recordatorios")


@app.get("/recordatorios")
def listar_recordatorios(fecha: date | None = None) -> list[dict]:
    """Recordatorios que salen en `fecha` (por defecto, hoy), sobre los datos de demo."""
    conn = conectar()
    try:
        cargar_datos_demo(conn)
        return recordatorios_para(conn, fecha or date.today())
    finally:
        conn.close()
