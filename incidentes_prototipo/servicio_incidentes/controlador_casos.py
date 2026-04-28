from typing import Any, Dict

from .caso import Caso
from .enums_dominio import EstadoCaso, parse_enum
from .servicio_gestion_casos import ServicioGestionCasos


class ControladorCasos:
    """
    C4: ctrlCasos — Controlador de Casos (API).
    """

    def __init__(self, servicio: ServicioGestionCasos) -> None:
        self._servicio = servicio

    def crear_caso(self, datos: Dict[str, Any]) -> Dict[str, Any]:
        print("[ControladorCasos] POST /casos")
        caso = self._servicio.crear_caso(
            id_caso=int(datos["id_caso"]),
            fecha_apertura=str(datos["fecha_apertura"]),
        )
        return self._caso_a_dict(caso)

    def asociar_incidente(self, datos: Dict[str, Any]) -> Dict[str, Any]:
        id_caso = int(datos["id_caso"])
        id_incidente = int(datos["id_incidente"])
        print(
            f"[ControladorCasos] POST /casos/{id_caso}/incidentes "
            f"(asociar id_incidente={id_incidente})"
        )
        caso = self._servicio.asociar_incidente_a_caso(id_caso, id_incidente)
        return self._caso_a_dict(caso)

    def cambiar_estado(self, datos: Dict[str, Any]) -> Dict[str, Any]:
        id_caso = int(datos["id_caso"])
        estado = parse_enum(EstadoCaso, datos["estado"])
        print(f"[ControladorCasos] PATCH /casos/{id_caso}")
        caso = self._servicio.cambiar_estado_caso(id_caso, estado)
        return self._caso_a_dict(caso)

    def _caso_a_dict(self, caso: Caso) -> Dict[str, Any]:
        return {
            "id_caso": caso.id_caso,
            "fecha_apertura": caso.fecha_apertura,
            "estado": caso.estado.value,
            "ids_incidentes": list(caso.ids_incidentes),
        }
