# <img src="iconos/libro.svg" width="28" alt=""> Fase 10. Shared library

La lógica repetida pasa a [jenkins-shared-lib/](../jenkins-shared-lib), que en Jenkins se registra como `ci-lib`.

```mermaid
flowchart LR
    J["Jenkinsfile con Library ci-lib"] --> S["smokeTest"]
    J --> D["desplegarContenedor"]
    J --> N["notificarResultado"]
    S --> H["Espera a /health"]
    D --> K["Reemplaza el contenedor"]
    N --> R["Resumen del build"]
```

| Paso | Uso |
|---|---|
| `smokeTest` | `smokeTest(url: 'http://dind:8081', minutos: 2)` |
| `desplegarContenedor` | `desplegarContenedor(nombre: 'tareas-prod', imagen: '...', puerto: 8082)` |
| `notificarResultado` | `notificarResultado()` en `post { always }` |

`smokeTest` convierte el tiempo agotado en `error`. Sin eso Jenkins marca el build como ABORTED y no se ejecuta el `post { failure }` que imprime los logs.

## Evidencia 10

![(a) Configuración de ci-lib: nombre ci-lib, versión por defecto main, versión sobrescribible, Modern SCM Git hacia http://gitea:3000/equipo07/jenkins-shared-lib.git con gitea-cred.](../evidencias/e10a_ci_lib.png)

*(a) Configuración de ci-lib: nombre ci-lib, versión por defecto main, versión sobrescribible, Modern SCM Git hacia http://gitea:3000/equipo07/jenkins-shared-lib.git con gitea-cred.*

`http://localhost:8080/manage/configure`

Log de `main` #7:

```text
22:Loading library ci-lib@main
Commit: c49f9f81d2852887341a60c84a5de020f30a1cee
================ RESUMEN DEL BUILD ================
Job:       tareas-api/main
Build:     #7
Rama:      main
Commit:    c49f9f8
Imagen:    7-c49f9f8
Resultado: SUCCESS
Duración:  1 min 32 sec
Detalle:   http://localhost:8080/job/tareas-api/job/main/7/
```

Líneas del Jenkinsfile: 263 con la lógica en línea y 252 con la librería.

---

[Anterior: fase 9](fase-09-produccion.md) | [Índice](../README.md) | [Siguiente: fase 11](fase-11-pruebas-de-falla.md)
