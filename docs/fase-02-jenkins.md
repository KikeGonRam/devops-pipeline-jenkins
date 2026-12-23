# <img src="iconos/engrane.svg" width="28" alt=""> Fase 2. Configuración inicial de Jenkins

El controlador no ejecuta builds: tiene 0 ejecutores y delega en `agente-python`, que se conecta por SSH.

```mermaid
sequenceDiagram
    participant C as Controlador
    participant A as agente-python
    C->>A: Conexión SSH con la credencial agente-ssh
    A-->>C: Agent successfully connected and online
    C->>A: Trabajo con etiqueta python
    A-->>C: Log, reportes y artefactos
```

| Campo del nodo | Valor |
|---|---|
| Ejecutores | 2 |
| Directorio remoto | `/home/jenkins/agent` |
| Etiquetas | `python docker` |
| Uso | Solo jobs que pidan la etiqueta |
| Lanzamiento | SSH a `jenkins-agent`, credencial `agente-ssh`, usuario `jenkins` |
| JavaPath | `/opt/java/openjdk/bin/java` |

También se creó el usuario `aprobador`, que autoriza los despliegues de la fase 9.

## Evidencia 2

![Nodes: agente-python y el nodo integrado (principal) en línea.](../evidencias/e2_nodos.png)

*Nodes: agente-python y el nodo integrado (principal) en línea.*

`http://localhost:8080/manage/computer/`

![Configuración del Built-In Node: Number of executors = 0.](../evidencias/e2b_builtin.png)

*Configuración del Built-In Node: Number of executors = 0.*

`http://localhost:8080/manage/computer/(built-in)/configure`

---

[Anterior: fase 1](fase-01-infraestructura.md) | [Índice](../README.md) | [Siguiente: fase 3](fase-03-aplicacion.md)
