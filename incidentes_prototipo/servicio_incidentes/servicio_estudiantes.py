from __future__ import annotations

from typing import Any, Dict, List, Optional

from .adaptador_fuente_estudiantes import AdaptadorFuenteEstudiantes
from .estudiante import Estudiante
from .incidente import Incidente
from .repositorio_incidentes import RepositorioIncidentes


class ServicioEstudiantes:
    """
    C4: svcEstudiantes — Servicio de Estudiantes.
    """

    def __init__(
        self,
        adaptador_fuente: AdaptadorFuenteEstudiantes,
        repositorio_incidentes: RepositorioIncidentes,
    ) -> None:
        self._fuente = adaptador_fuente
        self._repo_incidentes = repositorio_incidentes

    def buscar_y_filtrar_estudiantes(
        self, texto: str = "", curso: Optional[str] = None
    ) -> List[Estudiante]:
        print(
            "[ServicioEstudiantes] Caso de uso: buscar y filtrar estudiantes"
        )
        todos = self._fuente.listar_catalogo()
        texto_l = texto.lower().strip()
        curso_l = curso.lower().strip() if curso else ""

        def coincide(e: Estudiante) -> bool:
            ok_curso = not curso_l or curso_l in e.curso.lower()
            ok_texto = (
                not texto_l
                or texto_l in e.nombre_completo.lower()
                or texto_l in str(e.id_estudiante)
                or texto_l in e.curso.lower()
            )
            return ok_curso and ok_texto

        return [e for e in todos if coincide(e)]

    def obtener_informacion_estudiante(self, id_estudiante: int) -> Estudiante:
        print(
            "[ServicioEstudiantes] Caso de uso: visualizar información de estudiante "
            f"id_estudiante={id_estudiante}"
        )
        est = self._fuente.obtener_por_id(id_estudiante)
        if est is None:
            raise ValueError(f"Estudiante no encontrado: {id_estudiante}")
        return est

    def historial_incidentes_por_alumno(
        self,
        id_estudiante: int,
        fecha_desde: Optional[str] = None,
        fecha_hasta: Optional[str] = None,
    ) -> List[Incidente]:
        print(
            "[ServicioEstudiantes] Caso de uso: historial de incidentes por alumno "
            f"id_estudiante={id_estudiante}"
        )
        incidentes = self._repo_incidentes.listar_todos()
        filtrados: List[Incidente] = []
        for inc in incidentes:
            if any(inv.id_estudiante == id_estudiante for inv in inc.involucrados):
                if fecha_desde and inc.fecha_creacion < fecha_desde:
                    continue
                if fecha_hasta and inc.fecha_creacion > fecha_hasta:
                    continue
                filtrados.append(inc)
        filtrados.sort(key=lambda i: i.fecha_creacion)
        return filtrados

    def estudiante_a_dict(self, e: Estudiante) -> Dict[str, Any]:
        return {
            "id_estudiante": e.id_estudiante,
            "rut": e.rut,
            "nombre_completo": e.nombre_completo,
            "curso": e.curso,
        }
