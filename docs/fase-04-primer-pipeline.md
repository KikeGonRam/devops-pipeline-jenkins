# <img src="iconos/flujo.svg" width="28" alt=""> Fase 4. Primer pipeline declarativo

Primera versión del [Jenkinsfile](../tareas-api/Jenkinsfile): descarga el código, prepara el entorno y ejecuta las pruebas.

```mermaid
flowchart LR
    A["Checkout"] --> B["Info"] --> C["Preparar entorno"] --> D["Pruebas unitarias"] --> E["junit y cleanWs"]
```

| Opción | Para qué sirve |
|---|---|
| `skipDefaultCheckout(true)` | El checkout lo hace la etapa Checkout |
| `timestamps()` | Hora en cada línea del log |
| `timeout(30 min)` | Aborta builds colgados |
| `buildDiscarder` | Conserva los últimos 15 builds |
| `disableConcurrentBuilds()` | Evita dos ejecuciones del mismo job a la vez |

## Evidencia 4

![Stage View del job main con el build #1 en verde.](../evidencias/e4a_etapas.png)

*Stage View del job main con el build #1 en verde.*

`http://localhost:8080/job/tareas-api/job/main/`

![Reporte de pruebas del build #1: 7 pruebas aprobadas.](../evidencias/e4b_tests.png)

*Reporte de pruebas del build #1: 7 pruebas aprobadas.*

`http://localhost:8080/job/tareas-api/job/main/1/testReport/`

![Job tareas-api-ci (Pipeline script from SCM), build #1 · c49f9f8. Se creó y ejecutó después del multibranch para completar el paso 7.2 y quedó deshabilitado, como pide el paso 11.3. Las etapas con condición de rama se omiten porque no es un job multibranch.](../evidencias/e4_job_ci.png)

*Job tareas-api-ci (Pipeline script from SCM), build #1 · c49f9f8. Se creó y ejecutó después del multibranch para completar el paso 7.2 y quedó deshabilitado, como pide el paso 11.3. Las etapas con condición de rama se omiten porque no es un job multibranch.*

`http://localhost:8080/job/tareas-api-ci/`

Salida de la etapa Info (`main` #1):

```text
Build #1
Commit: 9f3c953118d0aada0a4f6e2e28f01cec948ebd4d
Nodo: agente-python
Workspace: /home/jenkins/agent/workspace/tareas-api_main
```

---

[Anterior: fase 3](fase-03-aplicacion.md) | [Índice](../README.md) | [Siguiente: fase 5](fase-05-calidad.md)
