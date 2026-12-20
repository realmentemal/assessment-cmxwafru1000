# NOTAS: reclamo Colegios Cordillera Azul

## El reclamo

1. **Correos duplicados:** Rodrigo Soto recibió 3 correos iguales el mismo día, uno por cada hijo en la red.
2. **Recordatorios a quien ya pagó:** a Paula Muñoz le descontaron el viernes y el martes le llegó un recordatorio.

La directora pidió que cada apoderado reciba un solo correo. Según Camila (Producto), lo más importante para la reunión del lunes son los duplicados, y los dos reclamos son urgentes.

## Causa

- `recordatorios_para` armaba **un recordatorio por cuota**, no por apoderado. Un apoderado con 3 hijos recibía 3 correos.
- El filtro `estado != 'pagada'` dejaba pasar las cuotas `en_proceso` (cargo automático ya enviado al banco, como el de Paula) y las `anulada`.

## Decisiones y por qué

| Decisión | Por qué |
|---|---|
| Un recordatorio por apoderado, con un bloque por colegio que trae su link de pago, su total y sus cuotas | Lo pidió la directora (Camila). Valentina confirmó que técnicamente se puede mandar un correo con un link por colegio, aunque nunca se ha hecho. |
| Remitente: si todas las cuotas son de un colegio, el de ese colegio; si son de varios, "Colegios Cordillera Azul" (`REMITENTE_RED`) | La red no tiene cuenta en Toku, así que es una decisión de producto. Camila me la dejó a mí y prefiere no confundir al apoderado. Un apoderado con un solo colegio ve lo mismo que antes. |
| Solo las cuotas `pendiente` generan recordatorio (quedan fuera `en_proceso` y `anulada`) | `en_proceso` significa que el cargo ya está en el banco (Diego). Si el banco lo rechaza, la cuota vuelve a `pendiente` (Valentina), así que el aviso se retoma solo. Una cuota anulada no se cobra. |
| Las cuotas `en_proceso` hace más de 3 días hábiles tampoco reciben recordatorio, por ahora | El banco responde en 2 a 3 días hábiles (Valentina), así que una cuota más antigua está pegada (Marcela Díaz, desde el 17/11). Avisarle al apoderado podría repetir el reclamo si el banco sí le descontó. Lo correcto es avisarle a Operaciones (ver pendientes). |
| Cambié el formato de la respuesta directamente, sin versionar el endpoint | Por tiempo. La alternativa era mantener `/recordatorios` con el formato antiguo y agregar `/v2/recordatorios` con el agrupado: más segura, pero con más código. Ignacio me dejó la decisión. |
| La agrupación se hace en Python y el SQL casi no cambia | El SQL tiene que funcionar en SQLite y en PostgreSQL. |

## Cómo lo probé

- **Tests de reglas con datos propios** (fixture `conn_vacia`), para no depender de personas de los datos de demo:
  - solo `pendiente` genera recordatorio (`en_proceso`, `anulada` y `pagada` no);
  - el rango de fechas (+3 y +4 días; −30 y −31 días) y el tipo `por_vencer`/`vencida`;
  - hijos en el mismo colegio → 1 recordatorio con 1 bloque y el total sumado;
  - hijos en varios colegios → 1 recordatorio, un bloque por colegio con su link y su total, y remitente de la red;
  - cada apoderado recibe solo lo suyo;
  - un hermano con cargo `en_proceso` no aparece en el correo.
- **Tests de regresión con los casos del reclamo:** Rodrigo recibe 1 solo recordatorio y Paula ninguno. El de Paula primero comprueba que su cuota sigue `en_proceso` y dentro del rango, para que no pase sin probar nada si cambian los datos de demo. Los dos tests originales siguen.
- **Los tests fallan con el código original** (11 de 22: estados, agrupación y casos del reclamo) **y pasan todos con el nuevo**. Los de rango de fechas pasan en ambos, porque ese comportamiento no cambió.
- **Llamé a la API** con `GET /recordatorios?fecha=2026-12-01`. Antes salían 11 recordatorios para 9 apoderados; ahora salen 4, uno por apoderado (Rodrigo, Jorge, Felipe y Luis).

## Pendiente

- **Coordinar el formato nuevo con Ignacio** y con el servicio que manda los correos. Si ese servicio no se adapta, se rompe.
- **Cuotas pegadas en `en_proceso`:** avisarle a Operaciones cuando una cuota pase de 3 días hábiles en proceso, usando `calendario.dias_habiles_entre` y `alertas.avisar_operaciones` como lo hace `rebotes.py`. Hay que evitar que la alerta se repita todos los días.
- **El recordatorio se repite a diario** mientras la cuota esté en el rango (hasta unos 34 correos por cuota). Habría que registrar cuándo se envió el último recordatorio y no repetirlo.
- **`calendario.py` solo tiene los feriados de 2026.**
