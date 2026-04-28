from dataclasses import dataclass


@dataclass
class Estudiante:
    """
    Modelo de dominio (modelo.plantuml).
    """

    id_estudiante: int
    rut: str
    nombre_completo: str
    curso: str
