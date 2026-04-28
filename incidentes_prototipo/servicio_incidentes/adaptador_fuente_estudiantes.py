from __future__ import annotations

from typing import Dict, List, Optional

from .estudiante import Estudiante


class AdaptadorFuenteEstudiantes:
    """
    C4: svcEstudiantes -> Fuente de Datos Institucional (sistema externo simulado).
    Catálogo alineado a modelo.plantuml (id_estudiante int).
    """

    def __init__(self, catalogo_inicial: Optional[Dict[int, Estudiante]] = None) -> None:
        if catalogo_inicial is not None:
            self._por_id: Dict[int, Estudiante] = dict(catalogo_inicial)
        else:
            self._por_id = {
                1001: Estudiante(
                    id_estudiante=1001,
                    rut="22.333.444-5",
                    nombre_completo="Ana Gómez",
                    curso="3B",
                ),
                1002: Estudiante(
                    id_estudiante=1002,
                    rut="11.222.333-4",
                    nombre_completo="Luis Pérez",
                    curso="3B",
                ),
                2005: Estudiante(
                    id_estudiante=2005,
                    rut="55.666.777-8",
                    nombre_completo="María López",
                    curso="2A",
                ),
            }

    def listar_catalogo(self) -> List[Estudiante]:
        print(
            "[AdaptadorFuenteEstudiantes] -> [Fuente de Datos Institucional] "
            "SELECT estudiantes (catálogo completo, simulado)"
        )
        return list(self._por_id.values())

    def obtener_por_id(self, id_estudiante: int) -> Optional[Estudiante]:
        print(
            "[AdaptadorFuenteEstudiantes] -> [Fuente de Datos Institucional] "
            f"SELECT estudiante WHERE id_estudiante={id_estudiante}"
        )
        return self._por_id.get(id_estudiante)
