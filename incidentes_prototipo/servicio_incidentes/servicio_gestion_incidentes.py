from __future__ import annotations

from typing import Any, Dict, List, Optional

from .enums_dominio import (
    EstadoIncidente,
    Gravedad,
    TipoAgresion,
    parse_enum,
)
from .incidente import Detalle, Incidente, Involucrado
from .repositorio_incidentes import RepositorioIncidentes


class ServicioGestionIncidentes:
    """
    C4: svcIncidentes — Servicio de Gestión de Incidentes.
    Entidades alineadas a modelo.plantuml.
    """

    def __init__(self, repositorio: RepositorioIncidentes) -> None:
        self._repositorio = repositorio
        self._siguiente_id_detalle = 1

    def registrar_incidente(
        self,
        id_incidente: int,
        fecha_creacion: str,
        gravedad: Gravedad,
        estado: EstadoIncidente,
        tipo: TipoAgresion,
        descripcion: str,
        involucrados: List[Involucrado],
        id_usuario_registra: Optional[int] = None,
    ) -> Incidente:
        print(
            "[ServicioGestionIncidentes] Caso de uso: registrar incidente "
            f"(id_incidente={id_incidente})"
        )
        self._simular_validacion_fuente_institucional(involucrados)

        incidente = Incidente(
            id_incidente=id_incidente,
            fecha_creacion=fecha_creacion,
            gravedad=gravedad,
            estado=estado,
            tipo=tipo,
            descripcion=descripcion,
            involucrados=involucrados,
            id_usuario_registra=id_usuario_registra,
        )
        self._repositorio.guardar(incidente)
        print(
            "[ServicioExterno] (simulado) Cola de correo: sin envío real en prototipo"
        )
        return incidente

    def obtener_por_id(self, id_incidente: int) -> Optional[Incidente]:
        return self._repositorio.buscar_por_id(id_incidente)

    def modificar_incidente(self, id_incidente: int, cambios: Dict[str, Any]) -> Incidente:
        print(
            "[ServicioGestionIncidentes] Caso de uso: modificar incidente "
            f"(id_incidente={id_incidente})"
        )
        actual = self._repositorio.buscar_por_id(id_incidente)
        if actual is None:
            raise ValueError(f"Incidente no encontrado: {id_incidente}")
        if "descripcion" in cambios:
            actual.descripcion = str(cambios["descripcion"])
        if "estado" in cambios:
            actual.estado = parse_enum(EstadoIncidente, cambios["estado"])
        if "gravedad" in cambios:
            actual.gravedad = parse_enum(Gravedad, cambios["gravedad"])
        self._repositorio.guardar(actual)
        return actual

    def registrar_accion_seguimiento(
        self,
        id_incidente: int,
        fecha: str,
        medida_tomada: str,
        descripcion: str,
    ) -> Incidente:
        print(
            "[ServicioGestionIncidentes] Caso de uso: registrar detalle de seguimiento "
            f"(incidente={id_incidente})"
        )
        actual = self._repositorio.buscar_por_id(id_incidente)
        if actual is None:
            raise ValueError(f"Incidente no encontrado: {id_incidente}")
        detalle = Detalle(
            id_detalle=self._siguiente_id_detalle,
            fecha=fecha,
            medida_tomada=medida_tomada,
            descripcion=descripcion,
        )
        self._siguiente_id_detalle += 1
        actual.detalles.append(detalle)
        self._repositorio.guardar(actual)
        return actual

    def _simular_validacion_fuente_institucional(
        self, involucrados: List[Involucrado]
    ) -> None:
        for inv in involucrados:
            print(
                "[ServicioGestionIncidentes] -> [Fuente de Datos Institucional] "
                f"validar id_estudiante={inv.id_estudiante} (simulado OK)"
            )

    def persistir(self, incidente: Incidente) -> None:
        self._repositorio.guardar(incidente)

    def buscar_incidentes(self, criterios: Dict[str, Any]) -> List[Incidente]:
        print(
            "[ServicioGestionIncidentes] Caso de uso: buscar y filtrar incidentes"
        )
        todos = self._repositorio.listar_todos()
        tipo = criterios.get("tipo")
        gravedad = criterios.get("gravedad")
        estado = criterios.get("estado")
        desc_sub = criterios.get("descripcion_contiene")
        fecha_desde = criterios.get("fecha_desde")
        fecha_hasta = criterios.get("fecha_hasta")

        def coincide(inc: Incidente) -> bool:
            if tipo is not None and inc.tipo != parse_enum(TipoAgresion, tipo):
                return False
            if gravedad is not None and inc.gravedad != parse_enum(Gravedad, gravedad):
                return False
            if estado is not None and inc.estado != parse_enum(EstadoIncidente, estado):
                return False
            if desc_sub is not None and str(desc_sub).lower() not in inc.descripcion.lower():
                return False
            if fecha_desde is not None and inc.fecha_creacion < str(fecha_desde):
                return False
            if fecha_hasta is not None and inc.fecha_creacion > str(fecha_hasta):
                return False
            return True

        return [inc for inc in todos if coincide(inc)]
