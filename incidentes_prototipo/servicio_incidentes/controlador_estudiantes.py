from __future__ import annotations

from typing import Any, Dict, List, Optional

from .servicio_estudiantes import ServicioEstudiantes


class ControladorEstudiantes:
    """
    C4: ctrlEstudiantes — Controlador de Estudiantes (API).
    """

    def __init__(self, servicio: ServicioEstudiantes) -> None:
        self._servicio = servicio

    def buscar_estudiantes(self, datos: Dict[str, Any]) -> List[Dict[str, Any]]:
        print("[ControladorEstudiantes] GET /estudiantes (búsqueda)")
        texto = str(datos.get("texto", "") or "")
        curso = datos.get("curso")
        curso_str = str(curso) if curso is not None else None
        estudiantes = self._servicio.buscar_y_filtrar_estudiantes(
            texto=texto, curso=curso_str
        )
        print("[ControladorEstudiantes] Respuesta 200 (simulada)")
        return [self._servicio.estudiante_a_dict(e) for e in estudiantes]

    def obtener_estudiante(self, id_estudiante: int) -> Dict[str, Any]:
        print(f"[ControladorEstudiantes] GET /estudiantes/{id_estudiante}")
        e = self._servicio.obtener_informacion_estudiante(id_estudiante)
        print("[ControladorEstudiantes] Respuesta 200 (simulada)")
        return self._servicio.estudiante_a_dict(e)

    def historial_incidentes(
        self,
        id_estudiante: int,
        fecha_desde: Optional[str] = None,
        fecha_hasta: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        print(
            f"[ControladorEstudiantes] GET /estudiantes/{id_estudiante}/historial-incidentes"
        )
        lista = self._servicio.historial_incidentes_por_alumno(
            id_estudiante, fecha_desde=fecha_desde, fecha_hasta=fecha_hasta
        )
        print("[ControladorEstudiantes] Respuesta 200 (simulada)")
        return [
            {
                "id_incidente": inc.id_incidente,
                "fecha_creacion": inc.fecha_creacion,
                "descripcion": inc.descripcion,
                "estado": inc.estado.value,
                "tipo": inc.tipo.value,
                "gravedad": inc.gravedad.value,
            }
            for inc in lista
        ]
