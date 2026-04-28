from __future__ import annotations

from .caso import Caso
from .enums_dominio import EstadoCaso, parse_enum
from .repositorio_casos import RepositorioCasos
from .servicio_gestion_incidentes import ServicioGestionIncidentes


class ServicioGestionCasos:
    """
    C4: svcCasos — Servicio de Gestión de Casos.
    Estados alineados a modelo.plantuml (EstadoCaso: ABIERTO, EN_GESTION, CERRADO).
    """

    def __init__(
        self,
        servicio_incidentes: ServicioGestionIncidentes,
        repositorio_casos: RepositorioCasos,
    ) -> None:
        self._servicio_incidentes = servicio_incidentes
        self._repositorio_casos = repositorio_casos

    def crear_caso(self, id_caso: int, fecha_apertura: str) -> Caso:
        print(f"[ServicioGestionCasos] Crear caso id_caso={id_caso} (EstadoCaso.ABIERTO)")
        caso = Caso(
            id_caso=id_caso,
            fecha_apertura=fecha_apertura,
            estado=EstadoCaso.ABIERTO,
            ids_incidentes=[],
        )
        self._repositorio_casos.guardar(caso)
        return caso

    def asociar_incidente_a_caso(self, id_caso: int, id_incidente: int) -> Caso:
        print(
            "[ServicioGestionCasos] Agrupar incidente en caso "
            f"(C4: consulta vía svcIncidentes) id_caso={id_caso} id_incidente={id_incidente}"
        )
        incidente = self._servicio_incidentes.obtener_por_id(id_incidente)
        if incidente is None:
            raise ValueError(f"Incidente no encontrado: {id_incidente}")
        caso = self._repositorio_casos.buscar_por_id(id_caso)
        if caso is None:
            raise ValueError(f"Caso no encontrado: {id_caso}")
        if id_incidente not in caso.ids_incidentes:
            caso.ids_incidentes.append(id_incidente)
        incidente.id_caso = id_caso
        self._servicio_incidentes.persistir(incidente)
        self._repositorio_casos.guardar(caso)
        return caso

    def cambiar_estado_caso(self, id_caso: int, nuevo_estado: EstadoCaso) -> Caso:
        print(
            f"[ServicioGestionCasos] Modificar estado del caso id_caso={id_caso} "
            f"-> {nuevo_estado.value}"
        )
        caso = self._repositorio_casos.buscar_por_id(id_caso)
        if caso is None:
            raise ValueError(f"Caso no encontrado: {id_caso}")
        caso.estado = parse_enum(EstadoCaso, nuevo_estado)
        self._repositorio_casos.guardar(caso)
        return caso
