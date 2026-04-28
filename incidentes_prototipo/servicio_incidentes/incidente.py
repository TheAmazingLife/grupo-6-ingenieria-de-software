from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional

from .enums_dominio import (
    EstadoIncidente,
    Gravedad,
    RolInvolucrado,
    TipoAgresion,
)


@dataclass
class Involucrado:
    """
    Clase de asociación Incidente–Estudiante (modelo.plantuml).
    """

    id_estudiante: int
    calidad: RolInvolucrado


@dataclass
class Detalle:
    """
    Acciones de seguimiento del incidente (modelo.plantuml: class Detalle).
    """

    id_detalle: int
    fecha: str
    medida_tomada: str
    descripcion: str


@dataclass
class Incidente:
    """
    Modelo de dominio (modelo.plantuml: class Incidente).
    id_caso enlaza con Caso (0..1); detalles = composición 1..* Detalle.
    """

    id_incidente: int
    fecha_creacion: str
    gravedad: Gravedad
    estado: EstadoIncidente
    tipo: TipoAgresion
    descripcion: str
    involucrados: List[Involucrado]
    id_caso: Optional[int] = None
    id_usuario_registra: Optional[int] = None
    detalles: List[Detalle] = field(default_factory=list)
