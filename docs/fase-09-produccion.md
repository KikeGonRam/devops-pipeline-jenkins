# <img src="iconos/usuario.svg" width="28" alt=""> Fase 9. Aprobación manual, producción y rollback

En `main`, después de staging, el pipeline espera a una persona. Si el despliegue falla, restaura la imagen anterior.

```mermaid
flowchart TD
    A["Smoke test staging"] --> B{"Aprobación, máximo 15 min"}
    B -->|"Abort o tiempo agotado"| X["ABORTED, producción no cambia"]
    B -->|"Promover"| C["Guardar imagen previa"]
    C --> D["Desplegar tareas-prod en 8082"]
    D --> E{"Producción responde"}
    E -->|"Sí"| F["SUCCESS"]
    E -->|"No"| G{"Existe imagen previa"}
    G -->|"Sí"| H["Rollback y FAILURE"]
    G -->|"No"| I["FAILURE"]
```

`beforeInput true` evalúa la rama antes de pedir la aprobación; sin él, `develop` también quedaría esperando.

## Evidencia 9

![(a) Build main #5 pausado esperando aprobación.](../evidencias/e9a_pausa_aprobacion.png)

*(a) Build main #5 pausado esperando aprobación.*

`http://localhost:8080/job/tareas-api/job/main/5/stages/`

![(a) Pantalla de aprobación como usuario «aprobador» (campo MOTIVO).](../evidencias/e9a_input.png)

*(a) Pantalla de aprobación como usuario «aprobador» (campo MOTIVO).*

`http://localhost:8080/job/tareas-api/job/main/5/input/`

![(b) Log de main #7: «Approved by aprobador» y «Aprobado. Motivo: Release final DEV-102 tras pruebas de falla».](../evidencias/e9b_log_aprobacion.png)

*(b) Log de main #7: «Approved by aprobador» y «Aprobado. Motivo: Release final DEV-102 tras pruebas de falla».*

`http://localhost:8080/job/tareas-api/job/main/7/console`

![(c) Producción respondiendo con la versión nueva (main #7: 7-c49f9f8).](../evidencias/e9c_produccion.png)

*(c) Producción respondiendo con la versión nueva (main #7: 7-c49f9f8).*

`http://localhost:8082/health`

![Build main #7 completo: aprobación y despliegue a producción.](../evidencias/e9d_estado_main7.png)

*Build main #7 completo: aprobación y despliegue a producción.*

`http://localhost:8080/job/tareas-api/job/main/7/stages/`

Prueba del rollback (`main` #6, escenario 6 de la fase 11):

```text
Imagen previa en producción: registry:5000/tareas-api:2-c40f259
Contenedor tareas-prod desplegado con registry:5000/tareas-api:6-a71d86f en el puerto 8082
Falló el despliegue a producción: intentando rollback
Contenedor tareas-prod desplegado con registry:5000/tareas-api:2-c40f259 en el puerto 8082
Rollback: se restauró la imagen registry:5000/tareas-api:2-c40f259
ERROR: Falla simulada
```

---

[Anterior: fase 8](fase-08-multibranch.md) | [Índice](../README.md) | [Siguiente: fase 10](fase-10-shared-library.md)
