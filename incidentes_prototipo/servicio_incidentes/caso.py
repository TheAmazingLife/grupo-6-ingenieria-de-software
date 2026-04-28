from dataclasses import dataclass, field
from typing import List

from .enums_dominio import EstadoCaso


@dataclass
class Caso:
    """
    Modelo de dominio (modelo.plantuml: class Caso).
    ids_incidentes materializa la asociación Caso agrupa Incidente.
    """

    id_caso: int
    fecha_apertura: str
    estado: EstadoCaso
    ids_incidentes: List[int] = field(default_factory=list)
