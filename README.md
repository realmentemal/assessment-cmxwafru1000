# recordatorios

Este servicio arma la lista de recordatorios de pago que les llegan por correo a los apoderados de Colegios Cordillera Azul, una red de cuatro colegios en Santiago (La Florida, Ñuñoa, Maipú y Puente Alto) que cobra sus mensualidades con Toku.

Corre una vez al día con la fecha de envío y devuelve los recordatorios de ese día. Cada uno dice a quién va (apoderado y correo), por qué alumno y qué cuota (periodo, monto y vencimiento), desde qué colegio sale (remitente y link de pago) y si la cuota está por vencer o vencida. Los correos los manda otro servicio.

## Qué cuotas se recuerdan

- Las que vencen hoy o en los próximos 3 días: `"tipo": "por_vencer"`.
- Las que llevan entre 1 y 30 días vencidas: `"tipo": "vencida"`.

Cada colegio de la red es una cuenta distinta en Toku, con su propio remitente y su propio link de pago.

## Cómo levantarlo

Necesitas Python 3.11 o superior.

1. Haz fork de este repositorio en GitHub y clona tu fork.
2. En la carpeta del repositorio, crea un entorno virtual, instala las dependencias y corre los tests:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   pytest
   ```

   En Windows, crea el entorno con `py -m venv .venv` y actívalo con `.venv\Scripts\activate`.

3. Levanta la API:

   ```bash
   uvicorn app.main:app --reload
   ```

   Y en otra terminal:

   ```bash
   curl "http://127.0.0.1:8000/recordatorios?fecha=2026-12-01"
   ```

   Sin `fecha`, usa la de hoy. La documentación interactiva queda en <http://127.0.0.1:8000/docs>.

En cada llamada, la API carga los datos de demo (`app/datos_demo.py`) en una base SQLite en memoria, así que no hay nada que configurar. Los datos tienen cuotas de octubre a diciembre de 2026.

En producción el servicio corre sobre PostgreSQL; acá usamos SQLite para que lo levantes en un minuto. El SQL tiene que funcionar en ambos.

## Módulos

| Archivo | Qué hace |
|---|---|
| `app/main.py` | La API: `GET /recordatorios?fecha=AAAA-MM-DD`. |
| `app/recordatorios.py` | Arma los recordatorios de una fecha. |
| `app/schema.sql` | Las tablas: colegios, apoderados, alumnos, cuotas y alertas para Operaciones. |
| `app/db.py` | Abre la conexión, crea las tablas y carga los datos de demo. |
| `app/datos_demo.py` | Los colegios, apoderados, alumnos y cuotas de demo. |
| `app/calendario.py` | Días hábiles en Chile, con los feriados de 2026. |
| `app/alertas.py` | Deja una alerta para que Operaciones revise una cuota a mano. |
| `app/rebotes.py` | Procesa los correos que rebotan. |
| `tests/` | Los tests, con pytest. |
