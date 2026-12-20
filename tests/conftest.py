import pytest

from app.db import cargar_datos_demo, conectar


@pytest.fixture
def conn():
    conn = conectar()
    cargar_datos_demo(conn)
    yield conn
    conn.close()
