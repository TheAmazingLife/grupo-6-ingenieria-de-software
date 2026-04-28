from typing import Dict, List, Optional

from .incidente import Incidente


class RepositorioIncidentes:
    """
    C4: repositorio (Backend) — persistencia de incidentes (clave id_incidente int).
    """

    def __init__(self) -> None:
        self._incidentes: Dict[int, Incidente] = {}

    def guardar(self, incidente: Incidente) -> None:
        self._incidentes[incidente.id_incidente] = incidente
        print(
            "[RepositorioIncidentes] -> [PostgreSQL] INSERT/UPDATE incidentes "
            f"id_incidente={incidente.id_incidente}"
        )

    def buscar_por_id(self, id_incidente: int) -> Optional[Incidente]:
        print(
            "[RepositorioIncidentes] -> [PostgreSQL] SELECT incidentes "
            f"WHERE id_incidente={id_incidente}"
        )
        return self._incidentes.get(id_incidente)

    def listar_todos(self) -> List[Incidente]:
        print(
            "[RepositorioIncidentes] -> [PostgreSQL] SELECT incidentes "
            f"(conjunto completo, n={len(self._incidentes)} filas, filtrado en app)"
        )
        return list(self._incidentes.values())
