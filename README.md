# IS2 — Sistema de incidentes escolares (material de curso)

## Requisitos

- [Python](https://www.python.org/) 3.10 o superior (recomendado 3.11+).

## Prototipo de incidentes (`incidentes_prototipo`)

Simula el flujo en consola (registro, casos, estudiantes, búsquedas) con inyección de dependencias y trazas tipo C4.

Desde la **raíz de este repositorio** (la carpeta que contiene `incidentes_prototipo/`):

```bash
python -m incidentes_prototipo
```

No hace falta instalar dependencias: solo la biblioteca estándar de Python.

Referencias útiles:

- Mapeo C4 ↔ código: [`incidentes_prototipo/c4_incidentes.txt`](incidentes_prototipo/c4_incidentes.txt)
- Modelo C4: [`ModeloC4/Modelo_C4.dsl`](ModeloC4/Modelo_C4.dsl)

## Prototipo de biblioteca (`biblioteca_prototipo`)

Ejemplo más pequeño de préstamos; se ejecuta desde su carpeta:

```bash
cd biblioteca_prototipo
python main.py
```

(O desde la raíz, ajustando `PYTHONPATH` si hace falta.)
