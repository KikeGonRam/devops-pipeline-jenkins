# <img src="iconos/subir.svg" width="28" alt=""> Fase 7. Despliegue a staging y smoke test

El pipeline levanta la imagen recién publicada en staging (puerto 8081) y comprueba el contenedor real.

```mermaid
flowchart TD
    A["Desplegar tareas-staging"] --> B{"Responde /health en 2 min"}
    B -->|"No"| X["FAILURE y logs del contenedor"]
    B -->|"Sí"| C["1. /health responde"]
    C --> D["2. La versión es la del build"]
    D --> E["3. POST /api/tareas devuelve 201"]
    E --> F["4. GET /api/tareas/99999 devuelve 404"]
```

El agente usa `dind:8081` y no `localhost:8081` porque el contenedor corre dentro del motor `dind`, que para el agente es otra máquina de la red.

## Evidencia 7

![(a) Staging responde con la versión del build main #1 (1-9f3c953).](../evidencias/e7a_staging.png)

*(a) Staging responde con la versión del build main #1 (1-9f3c953).*

`http://localhost:8081/health`

Log con los cuatro chequeos (`develop` #2):

```text
{"status":"ok","version":"2-3c3297b"}
Smoke test OK en http://dind:8081
1) Responde /health
{"status":"ok","version":"2-3c3297b"}
2) Es la versión correcta
3) La API crea tareas
+ test 201 = 201
4) Una tarea inexistente responde 404
+ test 404 = 404
```

---

[Anterior: fase 6](fase-06-imagen.md) | [Índice](../README.md) | [Siguiente: fase 8](fase-08-multibranch.md)
