from dataclasses import dataclass

from .enums_dominio import RolUsuario


@dataclass
class Usuario:
    """
    Modelo de dominio (modelo.plantuml).
    Relación: Usuario registra Incidente; Usuario gestiona Caso (no persistido en prototipo).
    """

    id_usuario: int
    rut: str
    nombre_completo: str
    correo: str
    rol: RolUsuario
