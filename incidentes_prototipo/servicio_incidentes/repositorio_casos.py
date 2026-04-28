from typing import Dict, List, Optional

from .caso import Caso


class RepositorioCasos:
    """
    C4: repositorio — persistencia de casos (clave id_caso int).
    """

    def __init__(self) -> None:
        self._casos: Dict[int, Caso] = {}

    def guardar(self, caso: Caso) -> None:
        self._casos[caso.id_caso] = caso
        print(
            f"[RepositorioCasos] -> [PostgreSQL] INSERT/UPDATE casos id_caso={caso.id_caso} "
            f"estado={caso.estado.value}"
        )

    def buscar_por_id(self, id_caso: int) -> Optional[Caso]:
        print(
            f"[RepositorioCasos] -> [PostgreSQL] SELECT casos WHERE id_caso={id_caso}"
        )
        return self._casos.get(id_caso)
