"""Datos de demo: la red Colegios Cordillera Azul, cuotas de octubre a diciembre de 2026."""

# (id, nombre, cuenta_toku, remitente, link_pago)
COLEGIOS = [
    (1, "Cordillera Azul La Florida", "tk-cl-10431", "Colegio Cordillera Azul La Florida",
     "https://pagos.toku.example/cordillera-azul-la-florida"),
    (2, "Cordillera Azul Ñuñoa", "tk-cl-10432", "Colegio Cordillera Azul Ñuñoa",
     "https://pagos.toku.example/cordillera-azul-nunoa"),
    (3, "Cordillera Azul Maipú", "tk-cl-10433", "Colegio Cordillera Azul Maipú",
     "https://pagos.toku.example/cordillera-azul-maipu"),
    (4, "Cordillera Azul Puente Alto", "tk-cl-10458", "Colegio Cordillera Azul Puente Alto",
     "https://pagos.toku.example/cordillera-azul-puente-alto"),
]

# (id, nombre, email)
APODERADOS = [
    (1, "Rodrigo Soto", "rodrigo.soto@example.com"),
    (2, "Sofía Herrera", "sofia.herrera@example.com"),
    (3, "Paula Muñoz", "paula.munoz@example.com"),
    (4, "Luis Vidal", "luis.vidal@example.com"),
    (5, "Jorge Pino", "jorge.pino@example.com"),
    (6, "Marcela Díaz", "marcela.diaz@example.com"),
    (7, "Felipe Araya", "felipe.araya@example.com"),
    (8, "Tomás Reyes", "tomas.reyes@example.com"),
    (9, "Andrea Lagos", "andrea.lagos@example.com"),
]

# (id, nombre, apoderado_id, colegio_id)
ALUMNOS = [
    (1, "Martina Soto", 1, 1),
    (2, "Lucas Soto", 1, 1),
    (3, "Emilia Soto", 1, 2),
    (4, "Josefa Herrera", 2, 2),
    (5, "Isidora Muñoz", 3, 1),
    (6, "Catalina Vidal", 4, 1),
    (7, "Joaquín Pino", 5, 3),
    (8, "Antonia Pino", 5, 3),
    (9, "Agustín Díaz", 6, 2),
    (10, "Mateo Araya", 7, 4),
    (11, "Benjamín Reyes", 8, 3),
    (12, "Maximiliano Lagos", 9, 4),
]

# (id, alumno_id, periodo, monto_clp, vencimiento, estado, en_proceso_desde, motivo_rechazo)
CUOTAS = [
    (1, 1, "2026-10", 185000, "2026-10-03", "pagada", None, None),
    (2, 2, "2026-10", 185000, "2026-10-03", "pagada", None, None),
    (3, 3, "2026-10", 210000, "2026-10-03", "pagada", None, None),
    (4, 4, "2026-10", 210000, "2026-10-03", "pagada", None, None),
    (5, 5, "2026-10", 185000, "2026-10-03", "pagada", None, None),
    (6, 6, "2026-10", 185000, "2026-10-24", "pagada", None, None),
    (7, 7, "2026-10", 168000, "2026-10-02", "pagada", None, None),
    (8, 8, "2026-10", 168000, "2026-10-02", "pagada", None, None),
    (9, 9, "2026-10", 210000, "2026-10-20", "pagada", None, None),
    (10, 10, "2026-10", 152000, "2026-10-25", "pagada", None, None),
    (11, 11, "2026-10", 168000, "2026-10-03", "pagada", None, None),
    (12, 12, "2026-10", 152000, "2026-10-03", "pagada", None, None),
    (13, 1, "2026-11", 185000, "2026-11-03", "pagada", None, None),
    (14, 2, "2026-11", 185000, "2026-11-03", "pagada", None, None),
    (15, 3, "2026-11", 210000, "2026-11-03", "pagada", None, None),
    (16, 4, "2026-11", 210000, "2026-11-03", "pagada", None, None),
    (17, 5, "2026-11", 185000, "2026-11-03", "pagada", None, None),
    (18, 6, "2026-11", 185000, "2026-11-24", "pendiente", None, "fondos insuficientes"),
    (19, 7, "2026-11", 168000, "2026-11-02", "pagada", None, None),
    (20, 8, "2026-11", 168000, "2026-11-02", "pagada", None, None),
    (21, 9, "2026-11", 210000, "2026-11-20", "en_proceso", "2026-11-17", None),
    (22, 10, "2026-11", 152000, "2026-11-25", "pendiente", None, None),
    (23, 11, "2026-11", 168000, "2026-11-03", "pagada", None, None),
    (24, 12, "2026-11", 152000, "2026-11-03", "pagada", None, None),
    (25, 1, "2026-12", 185000, "2026-12-03", "pendiente", None, None),
    (26, 2, "2026-12", 185000, "2026-12-03", "pendiente", None, None),
    (27, 3, "2026-12", 210000, "2026-12-03", "pendiente", None, None),
    (28, 4, "2026-12", 210000, "2026-12-03", "pagada", None, None),
    (29, 5, "2026-12", 185000, "2026-12-03", "en_proceso", "2026-11-27", None),
    (30, 6, "2026-12", 185000, "2026-12-24", "pendiente", None, None),
    (31, 7, "2026-12", 168000, "2026-12-02", "pendiente", None, None),
    (32, 8, "2026-12", 168000, "2026-12-02", "pendiente", None, None),
    (33, 9, "2026-12", 210000, "2026-12-20", "pendiente", None, None),
    (34, 10, "2026-12", 152000, "2026-12-25", "pendiente", None, None),
    (35, 11, "2026-12", 168000, "2026-12-03", "en_proceso", "2026-11-30", None),
    (36, 12, "2026-12", 152000, "2026-12-03", "anulada", None, None),
]
