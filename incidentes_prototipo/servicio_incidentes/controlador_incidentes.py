from __future__ import annotations

from typing import Any, Dict, List

from .enums_dominio import (
    EstadoIncidente,
    Gravedad,
    RolInvolucrado,
    TipoAgresion,
    parse_enum,
)
from .incidente import Incidente, Involucrado
from .servicio_gestion_incidentes import ServicioGestionIncidentes


class ControladorIncidentes:
    """
    C4: ctrlIncidentes — Controlador de Incidentes (API).
    """

    def __init__(self, servicio: ServicioGestionIncidentes) -> None:
        self._servicio = servicio

    def registrar_incidente(self, datos_solicitud: Dict[str, Any]) -> Dict[str, Any]:
        print("[ControladorIncidentes] POST /incidentes (registrar)")

        involucrados_raw = datos_solicitud.get("involucrados", [])
        involucrados: List[Involucrado] = [
            Involucrado(
                id_estudiante=int(x["id_estudiante"]),
                calidad=parse_enum(RolInvolucrado, x["calidad"]),
            )
            for x in involucrados_raw
        ]

        id_registra = datos_solicitud.get("id_usuario_registra")
        incidente = self._servicio.registrar_incidente(
            id_incidente=int(datos_solicitud["id_incidente"]),
            fecha_creacion=str(datos_solicitud["fecha_creacion"]),
            gravedad=parse_enum(Gravedad, datos_solicitud["gravedad"]),
            estado=parse_enum(EstadoIncidente, datos_solicitud["estado"]),
            tipo=parse_enum(TipoAgresion, datos_solicitud["tipo"]),
            descripcion=str(datos_solicitud["descripcion"]),
            involucrados=involucrados,
            id_usuario_registra=int(id_registra) if id_registra is not None else None,
        )
        print("[ControladorIncidentes] Respuesta 201 (simulada)")
        return self._incidente_a_dict(incidente)

    def obtener_incidente(self, id_incidente: int) -> Dict[str, Any]:
        print(f"[ControladorIncidentes] GET /incidentes/{id_incidente}")
        inc = self._servicio.obtener_por_id(id_incidente)
        if inc is None:
            print("[ControladorIncidentes] Respuesta 404 (simulada)")
            return {"error": "no_encontrado"}
        print("[ControladorIncidentes] Respuesta 200 (simulada)")
        return self._incidente_a_dict(inc)

    def modificar_incidente(self, datos: Dict[str, Any]) -> Dict[str, Any]:
        id_incidente = int(datos["id_incidente"])
        print(f"[ControladorIncidentes] PATCH /incidentes/{id_incidente}")
        cambios = {k: v for k, v in datos.items() if k != "id_incidente"}
        inc = self._servicio.modificar_incidente(id_incidente, cambios)
        return self._incidente_a_dict(inc)

    def registrar_accion_seguimiento(self, datos: Dict[str, Any]) -> Dict[str, Any]:
        id_incidente = int(datos["id_incidente"])
        print(
            f"[ControladorIncidentes] POST /incidentes/{id_incidente}/detalles-seguimiento"
        )
        inc = self._servicio.registrar_accion_seguimiento(
            id_incidente=id_incidente,
            fecha=str(datos["fecha"]),
            medida_tomada=str(datos["medida_tomada"]),
            descripcion=str(datos["descripcion"]),
        )
        return self._incidente_a_dict(inc)

    def buscar_incidentes(self, criterios: Dict[str, Any]) -> List[Dict[str, Any]]:
        print("[ControladorIncidentes] GET /incidentes?filtros=... (búsqueda)")
        lista = self._servicio.buscar_incidentes(criterios)
        print("[ControladorIncidentes] Respuesta 200 (simulada)")
        return [self._incidente_a_dict(inc) for inc in lista]

    def _incidente_a_dict(self, incidente: Incidente) -> Dict[str, Any]:
        return {
            "id_incidente": incidente.id_incidente,
            "fecha_creacion": incidente.fecha_creacion,
            "gravedad": incidente.gravedad.value,
            "estado": incidente.estado.value,
            "tipo": incidente.tipo.value,
            "descripcion": incidente.descripcion,
            "id_caso": incidente.id_caso,
            "id_usuario_registra": incidente.id_usuario_registra,
            "involucrados": [
                {"id_estudiante": i.id_estudiante, "calidad": i.calidad.value}
                for i in incidente.involucrados
            ],
            "detalles": [
                {
                    "id_detalle": d.id_detalle,
                    "fecha": d.fecha,
                    "medida_tomada": d.medida_tomada,
                    "descripcion": d.descripcion,
                }
                for d in incidente.detalles
            ],
        }
