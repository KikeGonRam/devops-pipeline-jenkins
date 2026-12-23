# <img src="iconos/escudo.svg" width="28" alt=""> Fase 5. Calidad en paralelo y quality gates

Estilo, seguridad y pruebas corren a la vez. Si un control falla, `failFast` interrumpe los demás y el pipeline se detiene.

```mermaid
flowchart LR
    P["Preparar entorno"] --> L["Lint: flake8"]
    P --> S["Seguridad: bandit"]
    P --> T["Pruebas y cobertura: pytest"]
    L --> Q{"Todos aprobados"}
    S --> Q
    T --> Q
    Q -->|"Sí"| N["Continúa el pipeline"]
    Q -->|"No"| X["FAILURE"]
```

| Gate | Herramienta | Bloquea si |
|---|---|---|
| Estilo | flake8 | Hay un error de estilo o sintaxis |
| Seguridad | bandit `-ll` | Hay hallazgos de severidad media o alta |
| Pruebas | pytest | Falla una prueba |
| Cobertura | pytest-cov | La cobertura es menor que `COBERTURA_MINIMA` |

## Evidencia 5

![(a) Pipeline Overview con las tres ramas paralelas (Lint, Seguridad, Pruebas y cobertura). Build main #1.](../evidencias/e5a_grafica.png)

*(a) Pipeline Overview con las tres ramas paralelas (Lint, Seguridad, Pruebas y cobertura). Build main #1.*

`http://localhost:8080/job/tareas-api/job/main/1/stages/`

![(b) Cobertura del build main #1 (93.02 %).](../evidencias/e5b_cobertura.png)

*(b) Cobertura del build main #1 (93.02 %).*

`http://localhost:8080/job/tareas-api/job/main/1/coverage/`

![(b) Página de warnings de flake8, build main #1 (sin hallazgos).](../evidencias/e5b_flake8.png)

*(b) Página de warnings de flake8, build main #1 (sin hallazgos).*

`http://localhost:8080/job/tareas-api/job/main/1/flake8/`

![(c) Build develop #6 con COBERTURA_MINIMA=100: falla el gate.](../evidencias/e5c_cobertura100.png)

*(c) Build develop #6 con COBERTURA_MINIMA=100: falla el gate.*

`http://localhost:8080/job/tareas-api/job/develop/6/stages/`

![(c) Línea que explica la falla: «FAIL Required test coverage of 100% not reached. Total coverage: 93.62%».](../evidencias/e5c_cobertura100_log.png)

*(c) Línea que explica la falla: «FAIL Required test coverage of 100% not reached. Total coverage: 93.62%».*

`http://localhost:8080/job/tareas-api/job/develop/6/console`

---

[Anterior: fase 4](fase-04-primer-pipeline.md) | [Índice](../README.md) | [Siguiente: fase 6](fase-06-imagen.md)
