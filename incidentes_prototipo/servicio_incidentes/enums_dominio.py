"""
Enumeraciones del modelo de dominio (modelo.plantuml).
"""

from enum import Enum
from typing import Type, TypeVar

E = TypeVar("E", bound=Enum)


def parse_enum(enum_cls: Type[E], value: object) -> E:
    """Convierte nombre de enum (str) o valor ya tipado desde JSON/dict."""
    if isinstance(value, enum_cls):
        return value
    if isinstance(value, str):
        return enum_cls[str(value)]
    raise TypeError(f"Valor no válido para {enum_cls.__name__}: {value!r}")


class RolUsuario(Enum):
    FUNCIONARIO = "FUNCIONARIO"
    ENCARGADO_CONVIVENCIA = "ENCARGADO_CONVIVENCIA"


class Gravedad(Enum):
    LEVE = "LEVE"
    GRAVE = "GRAVE"
    GRAVISIMA = "GRAVISIMA"


class EstadoIncidente(Enum):
    ABIERTO = "ABIERTO"
    EN_SEGUIMIENTO = "EN_SEGUIMIENTO"
    CERRADO = "CERRADO"


class EstadoCaso(Enum):
    ABIERTO = "ABIERTO"
    EN_GESTION = "EN_GESTION"
    CERRADO = "CERRADO"


class TipoAgresion(Enum):
    VERBAL = "VERBAL"
    FISICO = "FISICO"
    CIBERBULLYING = "CIBERBULLYING"
    OTRO = "OTRO"


class RolInvolucrado(Enum):
    PARTICIPANTE = "PARTICIPANTE"
    TESTIGO = "TESTIGO"
