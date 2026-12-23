# <img src="iconos/servidor.svg" width="28" alt=""> Arquitectura

## Componentes

```mermaid
flowchart LR
    Dev["Desarrollador"] -->|"git push"| Gitea["Gitea"]
    Gitea -->|"webhook"| Jenkins["Jenkins, controlador"]
    Jenkins -->|"SSH"| Agente["agente-python"]
    Agente -->|"clona"| Gitea
    Agente -->|"docker build y run"| Dind["dind, motor Docker"]
    Dind -->|"push y pull"| Registro["Registro privado"]
    Dind --> Staging["tareas-staging, 8081"]
    Dind --> Prod["tareas-prod, 8082"]
    Aprobador["Aprobador"] -->|"promueve"| Jenkins
```

## Pipeline completo

```mermaid
flowchart TD
    A["Checkout"] --> B["Versionado"] --> C["Info"] --> D["Preparar entorno"]
    D --> E["Lint"] & F["Seguridad"] & G["Pruebas y cobertura"]
    E & F & G --> H["Construir imagen"]
    H --> I{"Rama"}
    I -->|"feature"| Z["Fin"]
    I -->|"develop o main"| J["Publicar imagen"]
    J --> K["Desplegar a staging"] --> L["Smoke test"]
    L --> M{"Rama main"}
    M -->|"No"| Z
    M -->|"Sí"| N["Aprobación manual"] --> O["Desplegar a producción"] --> Z
```

## Decisiones

| Decisión | Motivo | Costo |
|---|---|---|
| Motor `dind` en lugar del socket del equipo | Los builds no controlan el Docker del equipo | Corre como `privileged` |
| Controlador con 0 ejecutores | Protege credenciales y estabilidad | Requiere un agente aparte |
| Etiqueta con build y SHA | Trazabilidad y rollback a una versión concreta | Más imágenes en el registro |
| Un solo worker de gunicorn | Las tareas viven en memoria y dos procesos no las comparten | Menos concurrencia |

---

[Índice](../README.md)
