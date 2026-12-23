# Pipeline de CI/CD con Jenkins

[![CI](https://github.com/KikeGonRam/devops-pipeline-jenkins/actions/workflows/ci.yml/badge.svg)](https://github.com/KikeGonRam/devops-pipeline-jenkins/actions/workflows/ci.yml) ![Jenkins](https://img.shields.io/badge/Jenkins-D24939?logo=jenkins&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white) ![Gitea](https://img.shields.io/badge/Gitea-609926?logo=gitea&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white) ![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white)

Laboratorio DevOps en contenedores: cada `git push` prueba, analiza, empaqueta, publica y despliega una API REST. A producción solo se llega con aprobación humana, y si el despliegue falla se restaura la versión anterior.

Autor: Luis Enrique Gonzalez Ramirez

```mermaid
flowchart LR
    Push["git push"] --> Calidad["Lint, seguridad y pruebas"] --> Imagen["Imagen versionada"] --> Staging["Staging y smoke test"] --> Aprob["Aprobación"] --> Prod["Producción"]
    Prod -.->|"si falla"| Roll["Rollback"]
```

![Pipeline completo en Jenkins](evidencias/e9d_estado_main7.png)

*Build `main` #7: aprobación y despliegue a producción.*

## Inicio rápido

```bash
cd infra
ssh-keygen -t ed25519 -f ./jenkins_agent_key -N "" -C jenkins-agent
cp .env.example .env    # pega aquí la llave pública
docker compose up -d --build
```

La configuración de Gitea y Jenkins está en la [guía de puesta en marcha](docs/instalacion.md).

| Servicio | Dirección |
|---|---|
| Gitea | `http://localhost:3000` |
| Jenkins | `http://localhost:8080` |
| Registro | `http://localhost:5001/v2/_catalog` |
| Staging | `http://localhost:8081/health` |
| Producción | `http://localhost:8082/health` |

## Fases

| | Fase | Contenido |
|---|---|---|
| <img src="docs/iconos/servidor.svg" width="20" alt=""> | 1 | [Infraestructura con Docker Compose](docs/fase-01-infraestructura.md) |
| <img src="docs/iconos/engrane.svg" width="20" alt=""> | 2 | [Configuración inicial de Jenkins](docs/fase-02-jenkins.md) |
| <img src="docs/iconos/codigo.svg" width="20" alt=""> | 3 | [Aplicación y repositorio en Gitea](docs/fase-03-aplicacion.md) |
| <img src="docs/iconos/flujo.svg" width="20" alt=""> | 4 | [Primer pipeline declarativo](docs/fase-04-primer-pipeline.md) |
| <img src="docs/iconos/escudo.svg" width="20" alt=""> | 5 | [Calidad en paralelo y quality gates](docs/fase-05-calidad.md) |
| <img src="docs/iconos/caja.svg" width="20" alt=""> | 6 | [Imagen Docker versionada y registro](docs/fase-06-imagen.md) |
| <img src="docs/iconos/subir.svg" width="20" alt=""> | 7 | [Despliegue a staging y smoke test](docs/fase-07-staging.md) |
| <img src="docs/iconos/rama.svg" width="20" alt=""> | 8 | [Pipeline multibranch y webhooks](docs/fase-08-multibranch.md) |
| <img src="docs/iconos/usuario.svg" width="20" alt=""> | 9 | [Aprobación manual, producción y rollback](docs/fase-09-produccion.md) |
| <img src="docs/iconos/libro.svg" width="20" alt=""> | 10 | [Shared library](docs/fase-10-shared-library.md) |
| <img src="docs/iconos/alerta.svg" width="20" alt=""> | 11 | [Romper el pipeline a propósito](docs/fase-11-pruebas-de-falla.md) |

Cada fase tiene su commit, con el código y las evidencias de esa etapa.

## Documentación

- [Arquitectura y diagramas](docs/arquitectura.md)
- [Puesta en marcha y problemas frecuentes](docs/instalacion.md)
- [Preguntas de control y reflexión](docs/preguntas.md)
- [Reporte en PDF](reporte/Reporte_Practica_Jenkins.pdf) y [en Word](reporte/Reporte_Practica_Jenkins.docx)

## Estructura

```text
infra/                Docker Compose, Jenkins y agente
tareas-api/           API en Flask, pruebas, Dockerfile y Jenkinsfile
jenkins-shared-lib/   Pasos reutilizables (ci-lib)
docs/                 Documentación por fase, diagramas e iconos
evidencias/           Capturas de pantalla
reporte/              Reporte de la práctica
```

## Integración continua en GitHub

El pipeline principal vive en Jenkins (ver arriba) y necesita el laboratorio local. Para que cualquiera pueda comprobar la API sin levantarlo, [`ci.yml`](.github/workflows/ci.yml) repite en GitHub Actions las etapas de calidad del `Jenkinsfile` de `tareas-api`: flake8, bandit, pytest con cobertura, construcción de la imagen y una prueba de humo sobre `/health`. Dependabot vigila las dependencias de Python, la imagen base y las Actions.

## Alcance

Es un laboratorio local. Usa HTTP sin TLS, un registro sin autenticación y `dind` en modo `privileged`, así que no debe exponerse a internet. Los cambios necesarios para producción están en las [preguntas de reflexión](docs/preguntas.md).
