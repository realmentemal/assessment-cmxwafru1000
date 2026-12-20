CREATE TABLE colegios (
    id          INTEGER PRIMARY KEY,
    nombre      TEXT NOT NULL,
    cuenta_toku TEXT NOT NULL UNIQUE,
    remitente   TEXT NOT NULL,
    link_pago   TEXT NOT NULL
);

CREATE TABLE apoderados (
    id     INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    email  TEXT NOT NULL UNIQUE
);

CREATE TABLE alumnos (
    id           INTEGER PRIMARY KEY,
    nombre       TEXT NOT NULL,
    apoderado_id INTEGER NOT NULL REFERENCES apoderados (id),
    colegio_id   INTEGER NOT NULL REFERENCES colegios (id)
);

CREATE TABLE cuotas (
    id               INTEGER PRIMARY KEY,
    alumno_id        INTEGER NOT NULL REFERENCES alumnos (id),
    periodo          TEXT NOT NULL,
    monto_clp        INTEGER NOT NULL CHECK (monto_clp > 0),
    vencimiento      DATE NOT NULL,
    estado           TEXT NOT NULL DEFAULT 'pendiente'
                     CHECK (estado IN ('pendiente', 'en_proceso', 'pagada', 'anulada')),
    en_proceso_desde DATE,
    motivo_rechazo   TEXT,
    UNIQUE (alumno_id, periodo)
);

CREATE INDEX cuotas_vencimiento ON cuotas (vencimiento);

CREATE TABLE alertas_operaciones (
    id        INTEGER PRIMARY KEY,
    cuota_id  INTEGER NOT NULL REFERENCES cuotas (id),
    motivo    TEXT NOT NULL,
    creada_en TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
