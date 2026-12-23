# <img src="iconos/rama.svg" width="28" alt=""> Fase 8. Pipeline multibranch y webhooks

Jenkins descubre las ramas, se dispara con cada push y aplica reglas distintas según la rama.

```mermaid
sequenceDiagram
    actor D as Desarrollador
    participant G as Gitea
    participant J as Jenkins
    participant A as Agente
    D->>G: git push
    G->>J: Webhook con token
    J->>G: Escanea ramas y lee el Jenkinsfile
    J->>A: Ejecuta el build de la rama
    A-->>J: Resultado y reportes
```

```mermaid
gitGraph
    commit id: "API inicial"
    branch develop
    commit id: "fix mensaje"
    branch feature/contador
    commit id: "contador"
    checkout develop
    merge feature/contador
    checkout main
    merge develop
```

| Rama | Calidad | Construir | Publicar | Staging | Producción |
|---|---|---|---|---|---|
| `feature/*` | Sí | Sí, solo valida | No | No | No |
| `develop` | Sí | Sí | Sí | Sí | No |
| `main` | Sí | Sí | Sí | Sí | Sí, con aprobación |

En esta fase se agregó `GET /api/tareas/contador` con dos pruebas.

## Evidencia 8

![(a) Job multibranch tareas-api con las ramas main, develop y feature/contador.](../evidencias/e8a_multibranch.png)

*(a) Job multibranch tareas-api con las ramas main, develop y feature/contador.*

`http://localhost:8080/job/tareas-api/`

![(b) Webhook en Gitea: entregas recientes con la marca de éxito (HTTP 200) incluida la «Test de entrega».](../evidencias/e8b_webhook.png)

*(b) Webhook en Gitea: entregas recientes con la marca de éxito (HTTP 200) incluida la «Test de entrega».*

`http://localhost:3000/equipo07/tareas-api/settings/hooks/1`

![(c) Build feature/contador #1: solo corren calidad y construcción; publicar, staging, smoke test, aprobación y producción aparecen omitidas (grises).](../evidencias/e8c_feature.png)

*(c) Build feature/contador #1: solo corren calidad y construcción; publicar, staging, smoke test, aprobación y producción aparecen omitidas (grises).*

`http://localhost:8080/job/tareas-api/job/feature%252Fcontador/1/stages/`

![(d) Build develop #2 disparado automáticamente al fusionar el Pull Request feature/contador → develop (webhook).](../evidencias/e8d_develop.png)

*(d) Build develop #2 disparado automáticamente al fusionar el Pull Request feature/contador → develop (webhook).*

`http://localhost:8080/job/tareas-api/job/develop/2/stages/`

![Pull Request #1 feature/contador → develop, fusionado.](../evidencias/e8_pr.png)

*Pull Request #1 feature/contador → develop, fusionado.*

`http://localhost:3000/equipo07/tareas-api/pulls/1`

---

[Anterior: fase 7](fase-07-staging.md) | [Índice](../README.md) | [Siguiente: fase 9](fase-09-produccion.md)
