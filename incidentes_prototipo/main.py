"""
Prototipo del backend de incidentes (modelo.plantuml + C4).

Ejecución desde la raíz del repositorio:

    python -m incidentes_prototipo
"""

from __future__ import annotations

from incidentes_prototipo.servicio_incidentes.adaptador_fuente_estudiantes import (
    AdaptadorFuenteEstudiantes,
)
from incidentes_prototipo.servicio_incidentes.controlador_casos import ControladorCasos
from incidentes_prototipo.servicio_incidentes.controlador_estudiantes import (
    ControladorEstudiantes,
)
from incidentes_prototipo.servicio_incidentes.controlador_incidentes import (
    ControladorIncidentes,
)
from incidentes_prototipo.servicio_incidentes.repositorio_casos import RepositorioCasos
from incidentes_prototipo.servicio_incidentes.repositorio_incidentes import (
    RepositorioIncidentes,
)
from incidentes_prototipo.servicio_incidentes.servicio_estudiantes import ServicioEstudiantes
from incidentes_prototipo.servicio_incidentes.servicio_gestion_casos import (
    ServicioGestionCasos,
)
from incidentes_prototipo.servicio_incidentes.servicio_gestion_incidentes import (
    ServicioGestionIncidentes,
)

_ANCHO_SEP = 76


def separador_grupo(titulo: str) -> None:
    """Separación fuerte entre bloques del guion (consola)."""
    linea = "=" * _ANCHO_SEP
    print()
    print(linea)
    print(f"  {titulo}")
    print(linea)
    print()


def separador_paso(titulo: str) -> None:
    """Separación ligera entre pasos dentro del mismo bloque."""
    linea = "-" * _ANCHO_SEP
    print()
    print(linea)
    print(f"  {titulo}")
    print(linea)


def subtitulo_resultado(texto: str) -> None:
    """Etiqueta breve antes de un dict / resultado."""
    print()
    print(f"  ▸ {texto}")


def simular_contexto_web_alta_incidente() -> None:
    print("[Aplicación Web] Funcionario abre formulario de nuevo incidente")
    print(
        "[Servidor de Contenido Estático] Sirve bundle React / assets (simulado)"
    )
    print("[Bucket Supabase] Sin adjuntos en este guion (evidencia omitida)")


def simular_gateway_incidentes() -> None:
    print("[API Gateway] Encaminando solicitud al Backend -> Controlador de Incidentes")


def simular_gateway_estudiantes() -> None:
    print(
        "[API Gateway] Encaminando solicitud al Backend -> Controlador de Estudiantes"
    )


def prototipo_registro_y_detalle(ctrl: ControladorIncidentes) -> int:
    simular_contexto_web_alta_incidente()
    simular_gateway_incidentes()

    solicitud_registro = {
        "id_incidente": 1,
        "fecha_creacion": "2026-04-27T10:15:00",
        "gravedad": "LEVE",
        "estado": "ABIERTO",
        "tipo": "VERBAL",
        "descripcion": "Conflicto verbal en el patio durante el recreo.",
        "id_usuario_registra": 10,
        "involucrados": [
            {"id_estudiante": 1001, "calidad": "PARTICIPANTE"},
            {"id_estudiante": 1002, "calidad": "TESTIGO"},
        ],
    }

    separador_paso("Prototipo — Registrar incidente")
    alta = ctrl.registrar_incidente(solicitud_registro)
    subtitulo_resultado("Alta registrada (JSON simulado)")
    print(alta)

    simular_gateway_incidentes()
    separador_paso("Prototipo — Detalle de incidente")
    detalle = ctrl.obtener_incidente(1)
    subtitulo_resultado("Detalle")
    print(detalle)

    return 1


def simular_contexto_encargado() -> None:
    print(
        "\n[Aplicación Web] Encargado de convivencia: vista de seguimiento (simulado)"
    )
    print("[Servidor de Contenido Estático] Sirve mismos activos estáticos")


def simular_gateway_casos() -> None:
    print("[API Gateway] Encaminando al Controlador de Casos / Incidentes")


def prototipo_seguimiento_y_casos(
    ctrl_inc: ControladorIncidentes,
    ctrl_casos: ControladorCasos,
    id_incidente: int,
) -> None:
    simular_contexto_encargado()
    simular_gateway_casos()

    separador_paso("Prototipo — Modificar incidente")
    ctrl_inc.modificar_incidente(
        {
            "id_incidente": id_incidente,
            "descripcion": (
                "Conflicto verbal en el patio; mediación inicial con docente "
                "de turno (texto actualizado)."
            ),
        }
    )

    simular_gateway_casos()
    separador_paso("Prototipo — Detalle de seguimiento (Detalle)")
    ctrl_inc.registrar_accion_seguimiento(
        {
            "id_incidente": id_incidente,
            "fecha": "2026-04-28T09:00:00",
            "medida_tomada": "Reunión breve con familias",
            "descripcion": "Compromiso de conducta acordado.",
        }
    )

    simular_gateway_casos()
    separador_paso("Prototipo — Crear caso y agrupar incidente")
    ctrl_casos.crear_caso(
        {"id_caso": 101, "fecha_apertura": "2026-04-27T11:00:00"}
    )
    ctrl_casos.asociar_incidente({"id_caso": 101, "id_incidente": id_incidente})

    simular_gateway_casos()
    separador_paso("Prototipo — Modificar estado del caso")
    ctrl_casos.cambiar_estado({"id_caso": 101, "estado": "EN_GESTION"})
    ctrl_casos.cambiar_estado({"id_caso": 101, "estado": "CERRADO"})

    simular_gateway_incidentes()
    separador_paso("Prototipo — Estado final del incidente")
    print(ctrl_inc.obtener_incidente(id_incidente))


def prototipo_estudiantes_y_busqueda(
    ctrl_inc: ControladorIncidentes,
    ctrl_est: ControladorEstudiantes,
) -> None:
    print(
        "\n[Aplicación Web] Funcionario: buscador y perfil de estudiante (simulado)"
    )
    print("[Servidor de Contenido Estático] Sirve activos de la vista alumnos")

    simular_gateway_estudiantes()
    separador_paso("Prototipo — Buscar y filtrar estudiantes")
    coincidencias = ctrl_est.buscar_estudiantes({"texto": "Ana", "curso": "3B"})
    subtitulo_resultado("Lista de estudiantes (JSON simulado)")
    print(coincidencias)

    simular_gateway_estudiantes()
    separador_paso("Prototipo — Información de estudiante")
    ficha = ctrl_est.obtener_estudiante(1001)
    subtitulo_resultado("Ficha")
    print(ficha)

    simular_gateway_incidentes()
    separador_paso("Prototipo — Alta adicional para historial (mismo alumno)")
    ctrl_inc.registrar_incidente(
        {
            "id_incidente": 2,
            "fecha_creacion": "2026-05-02T14:00:00",
            "gravedad": "LEVE",
            "estado": "ABIERTO",
            "tipo": "VERBAL",
            "descripcion": "Discusión en aula durante clase de ciencias.",
            "id_usuario_registra": 10,
            "involucrados": [{"id_estudiante": 1001, "calidad": "PARTICIPANTE"}],
        }
    )

    simular_gateway_estudiantes()
    separador_paso("Prototipo — Historial de incidentes del alumno")
    historial_sin_filtro = ctrl_est.historial_incidentes(1001)
    subtitulo_resultado("Historial completo (orden por fecha_creacion)")
    print(historial_sin_filtro)

    simular_gateway_estudiantes()
    separador_paso("Prototipo — Historial con lapso temporal")
    historial_filtrado = ctrl_est.historial_incidentes(
        1001,
        fecha_desde="2026-04-27T00:00:00",
        fecha_hasta="2026-04-28T23:59:59",
    )
    subtitulo_resultado("Historial en ventana abril 2026 (solo id_incidente=1)")
    print(historial_filtrado)

    simular_gateway_incidentes()
    separador_paso("Prototipo — Buscar y filtrar incidentes")
    resultado_busqueda = ctrl_inc.buscar_incidentes(
        {
            "tipo": "VERBAL",
            "descripcion_contiene": "patio",
        }
    )
    subtitulo_resultado("Incidentes VERBAL con 'patio' en descripción")
    print(resultado_busqueda)


def main() -> None:
    repositorio_incidentes = RepositorioIncidentes()
    repositorio_casos = RepositorioCasos()
    adaptador_fuente = AdaptadorFuenteEstudiantes()

    servicio_incidentes = ServicioGestionIncidentes(repositorio_incidentes)
    servicio_casos = ServicioGestionCasos(servicio_incidentes, repositorio_casos)
    servicio_estudiantes = ServicioEstudiantes(
        adaptador_fuente, repositorio_incidentes
    )

    controlador_incidentes = ControladorIncidentes(servicio_incidentes)
    controlador_casos = ControladorCasos(servicio_casos)
    controlador_estudiantes = ControladorEstudiantes(servicio_estudiantes)

    separador_grupo("Prototipo — Registro y detalle de incidente")
    id_inc = prototipo_registro_y_detalle(controlador_incidentes)

    separador_grupo("Prototipo — Seguimiento, caso y estados")
    prototipo_seguimiento_y_casos(
        controlador_incidentes, controlador_casos, id_inc
    )

    separador_grupo("Prototipo — Estudiantes, historial y búsqueda de incidentes")
    prototipo_estudiantes_y_busqueda(
        controlador_incidentes, controlador_estudiantes
    )

    separador_grupo("Prototipo — Fin de ejecución")


if __name__ == "__main__":
    main()
