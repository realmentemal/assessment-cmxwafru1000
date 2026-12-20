from datetime import date, timedelta

# Feriados nacionales de Chile en 2026.
FERIADOS_2026 = frozenset({
    date(2026, 1, 1),    # Año Nuevo
    date(2026, 4, 3),    # Viernes Santo
    date(2026, 4, 4),    # Sábado Santo
    date(2026, 5, 1),    # Día del Trabajo
    date(2026, 5, 21),   # Día de las Glorias Navales
    date(2026, 6, 21),   # Día Nacional de los Pueblos Indígenas
    date(2026, 6, 29),   # San Pedro y San Pablo
    date(2026, 7, 16),   # Virgen del Carmen
    date(2026, 8, 15),   # Asunción de la Virgen
    date(2026, 9, 18),   # Independencia Nacional
    date(2026, 9, 19),   # Glorias del Ejército
    date(2026, 10, 12),  # Encuentro de Dos Mundos
    date(2026, 10, 31),  # Día de las Iglesias Evangélicas y Protestantes
    date(2026, 11, 1),   # Día de Todos los Santos
    date(2026, 12, 8),   # Inmaculada Concepción
    date(2026, 12, 25),  # Navidad
})


def es_dia_habil(d: date) -> bool:
    return d.weekday() < 5 and d not in FERIADOS_2026


def dias_habiles_entre(desde: date, hasta: date) -> int:
    """Días hábiles después de `desde`, hasta `hasta` inclusive."""
    return sum(
        1
        for n in range(1, (hasta - desde).days + 1)
        if es_dia_habil(desde + timedelta(days=n))
    )
