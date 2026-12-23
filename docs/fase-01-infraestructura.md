# <img src="iconos/servidor.svg" width="28" alt=""> Fase 1. Infraestructura con Docker Compose

Cinco servicios en la red `ci-net`, levantados con un solo comando desde [infra/docker-compose.yml](../infra/docker-compose.yml).

```mermaid
flowchart LR
    U["Equipo local"] -->|"3000"| G["gitea"]
    U -->|"8080"| J["jenkins (controlador)"]
    U -->|"5001"| R["registry"]
    U -->|"8081 y 8082"| D["dind"]
    subgraph red["red ci-net"]
        G
        J
        A["jenkins-agent"]
        D
        R
    end
    J -->|"SSH 22"| A
    A -->|"tcp 2375"| D
    D -->|"push y pull 5000"| R
```

| Servicio | Imagen | Función |
|---|---|---|
| gitea | `gitea/gitea:1.22` | Servidor Git y webhooks |
| jenkins | `jenkins/jenkins:lts-jdk21` con plugins | Controlador: agenda y muestra los builds |
| jenkins-agent | `jenkins/ssh-agent:jdk21` con Python y Docker CLI | Ejecuta los pasos del pipeline |
| dind | `docker:27-dind` | Motor Docker aislado |
| registry | `registry:2` | Registro privado de imágenes |

## Evidencia 1

```text
NAME            IMAGE                                                                     COMMAND                  SERVICE         CREATED          STATUS          PORTS
dind            docker:27-dind                                                            "dockerd-entrypoint.…"   dind            12 days ago      Up 29 minutes   0.0.0.0:8081-8082->8081-8082/tcp, [::]:8081-8082->8081-8082/tcp
gitea           gitea/gitea:1.22                                                          "/usr/bin/entrypoint…"   gitea           12 days ago      Up 30 minutes   0.0.0.0:3000->3000/tcp, [::]:3000->3000/tcp
jenkins         sha256:df8be452d024   "/usr/bin/tini -- /u…"   jenkins         6 days ago       Up 29 minutes   0.0.0.0:8080->8080/tcp, [::]:8080->8080/tcp
jenkins-agent   lab-ci-jenkins-agent                                                      "setup-sshd"             jenkins-agent   15 minutes ago   Up 15 minutes   22/tcp
registry        registry:2                                                                "/entrypoint.sh /etc…"   registry        12 days ago      Up 30 minutes   0.0.0.0:5001->5000/tcp, [::]:5001->5000/tcp
```

---

[Índice](../README.md) | [Siguiente: fase 2](fase-02-jenkins.md)
