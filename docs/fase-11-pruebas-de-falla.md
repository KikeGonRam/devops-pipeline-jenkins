# <img src="iconos/alerta.svg" width="28" alt=""> Fase 11. Romper el pipeline a propósito

Siete fallas controladas para comprobar que cada una se detiene en su etapa.

```mermaid
flowchart LR
    C["Calidad"] --> I["Construir imagen"] --> S["Smoke test staging"] --> A["Aprobación"] --> P["Producción"]
    E1["1. Prueba, 2. Estilo, 3. Seguridad"] -.-> C
    E4["4. Imagen base inexistente"] -.-> I
    E5["5. Puerto equivocado"] -.-> S
    E7["7. Aprobación rechazada"] -.-> A
    E6["6. Falla simulada"] -.-> P
```

## Evidencia 11

| # | Build | Etapa que falló | Línea del log | Se detuvo donde debía |
|---|---|---|---|---|
| 1 | feature/romper-1 #1 | Pruebas y cobertura | FAILED tests/test_api.py::test_health - assert 200 == 201 | Sí |
| 2 | feature/romper-2 #1 | Lint (flake8) | app/__init__.py:1:1: F401 'sys' imported but unused | Sí |
| 3 | feature/romper-3 #1 | Seguridad (bandit) | >> Issue: [B201:flask_debug_true] ... Severity: High (reports/bandit.txt) | Sí |
| 4 | feature/romper-4 #1 | Construir imagen | ERROR: docker.io/library/python:3.12-slm: not found | Sí |
| 5 | develop #4 (tras fusionar feature/romper-5) | Smoke test staging | ERROR: smokeTest: http://dind:8081/health no respondió en 2 min (+ logs: gunicorn «Listening at: http://0.0.0.0:5001») | Sí |
| 6 | main #6 (SIMULAR_FALLA_PROD=true) | Desplegar a producción | ERROR: Falla simulada → «Rollback: se restauró la imagen registry:5000/tareas-api:2-c40f259» | Sí |
| 7 | main #5 | Aprobación a producción | Rejected by aprobador → ABORTED; producción sin cambios (2-c40f259) | Sí |

En el escenario 5, el primer intento (`develop` #3) terminó en ABORTED; tras corregir `smokeTest`, `develop` #4 terminó en FAILURE.

### Escenario 1. Una prueba

![feature/romper-1 #1: falla Pruebas y cobertura.](../evidencias/e11_1_etapas.png)

*feature/romper-1 #1: falla Pruebas y cobertura.*

`http://localhost:8080/job/tareas-api/job/feature%252Fromper-1/1/stages/`

![El reporte JUnit señala test_health.](../evidencias/e11_1_tests.png)

*El reporte JUnit señala test_health.*

`.../feature%252Fromper-1/1/testReport/`

### Escenario 2. El estilo

![feature/romper-2 #1: falla Lint (flake8); la línea F401 se ve en el log.](../evidencias/e11_2_etapas.png)

*feature/romper-2 #1: falla Lint (flake8); la línea F401 se ve en el log.*

`http://localhost:8080/job/tareas-api/job/feature%252Fromper-2/1/stages/`

![Warnings muestra F401.](../evidencias/e11_2_flake8.png)

*Warnings muestra F401.*

`.../feature%252Fromper-2/1/flake8/`

### Escenario 3. La seguridad

![feature/romper-3 #1: falla Seguridad (bandit).](../evidencias/e11_3_etapas.png)

*feature/romper-3 #1: falla Seguridad (bandit).*

`http://localhost:8080/job/tareas-api/job/feature%252Fromper-3/1/stages/`

![bandit.txt reporta B201.](../evidencias/e11_3_bandit.png)

*bandit.txt reporta B201.*

`.../feature%252Fromper-3/1/artifact/reports/bandit.txt`

### Escenario 4. El Dockerfile

![feature/romper-4 #1: falla Construir imagen.](../evidencias/e11_4_etapas.png)

*feature/romper-4 #1: falla Construir imagen.*

`http://localhost:8080/job/tareas-api/job/feature%252Fromper-4/1/stages/`

### Escenario 5. El arranque

![develop #4: falla Smoke test staging por timeout.](../evidencias/e11_5_etapas.png)

*develop #4: falla Smoke test staging por timeout.*

`http://localhost:8080/job/tareas-api/job/develop/4/stages/`

![develop #4: resultado FAILURE.](../evidencias/e11_5_estado.png)

*develop #4: resultado FAILURE.*

`http://localhost:8080/job/tareas-api/job/develop/4/`

### Escenario 6. Producción

![main #6: falla Desplegar a producción (Falla simulada).](../evidencias/e11_6_etapas.png)

*main #6: falla Desplegar a producción (Falla simulada).*

`http://localhost:8080/job/tareas-api/job/main/6/stages/`

![main #6 con descripción «ROLLBACK a registry:5000/tareas-api:2-c40f259».](../evidencias/e11_6_estado.png)

*main #6 con descripción «ROLLBACK a registry:5000/tareas-api:2-c40f259».*

`http://localhost:8080/job/tareas-api/job/main/6/`

![Producción conserva la versión previa 2-c40f259.](../evidencias/e11_6_prod.png)

*Producción conserva la versión previa 2-c40f259.*

`http://localhost:8082/health`

### Escenario 7. La aprobación

![main #5: ABORTED en Aprobación a producción.](../evidencias/e11_7_etapas.png)

*main #5: ABORTED en Aprobación a producción.*

`http://localhost:8080/job/tareas-api/job/main/5/stages/`

![Console: «Rejected by aprobador».](../evidencias/e11_7_console.png)

*Console: «Rejected by aprobador».*

`http://localhost:8080/job/tareas-api/job/main/5/console`

## Impacto de romper develop

`develop` alimenta staging. Si queda rota, el equipo pierde el ambiente compartido, los demás Pull Request heredan el build rojo y se bloquea el camino a producción. Aquí se resolvió con `git revert` y `develop` #5 volvió a pasar.

---

[Anterior: fase 10](fase-10-shared-library.md) | [Índice](../README.md)
