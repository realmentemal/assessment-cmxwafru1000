import pytest

from app.db import cargar_datos_demo, conectar


@pytest.fixture
def conn():
    conn = conectar()
    cargar_datos_demo(conn)
    yield conn
    conn.close()


@pytest.fixture
def conn_vacia():
    """Base con las tablas creadas y sin datos, para que cada test arme los suyos."""
    conn = conectar()
    yield conn
    conn.close()
