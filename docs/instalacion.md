# <img src="iconos/engrane.svg" width="28" alt=""> Puesta en marcha

Requisitos: Docker con al menos 6 GB de RAM, Compose v2, Git y los puertos 3000, 5001, 8080, 8081 y 8082 libres.

## 1. Llave SSH del agente

```bash
cd infra
ssh-keygen -t ed25519 -f ./jenkins_agent_key -N "" -C jenkins-agent
cp .env.example .env
```

Copia el contenido de `jenkins_agent_key.pub` en `.env`. La llave privada no se sube: está en `.gitignore`.

## 2. Levantar los servicios

```bash
docker compose up -d --build
docker compose ps
```

## 3. Gitea

1. En `http://localhost:3000` instala con SQLite3 y crea el usuario `equipo07`.
2. Crea los repositorios `tareas-api` y `jenkins-shared-lib`, y sube a cada uno el contenido de su carpeta.
3. Genera un token llamado `jenkins` con permiso de lectura de repositorios.

Si usas otro usuario, cambia `equipo07` en las URL de Jenkins.

## 4. Jenkins

1. Obtén la contraseña inicial: `docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword`.
2. Crea el usuario `admin` y el usuario `aprobador`.
3. Pon en 0 los ejecutores del Built-In Node.
4. Crea las credenciales `agente-ssh` (usuario `jenkins` y la llave privada) y `gitea-cred` (usuario de Gitea y token).
5. Registra el nodo `agente-python` con los valores de la [fase 2](fase-02-jenkins.md).
6. Registra la librería `ci-lib` como se ve en la [fase 10](fase-10-shared-library.md).
7. Crea el job multibranch `tareas-api` con Scan by webhook y el token `tareas-api-token`.

## 5. Webhook en Gitea

URL `http://jenkins:8080/multibranch-webhook-trigger/invoke?token=tareas-api-token`, método POST, tipo `application/json`, eventos de push.

## 6. Pruebas en local

```bash
cd tareas-api
python -m venv .venv
. .venv/bin/activate
pip install -r requirements-dev.txt
pytest --cov=app
flake8 app tests
```

## Problemas frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| `Invalid user agente-ssh` en el agente | Se puso el ID de la credencial como usuario | El usuario SSH es `jenkins` |
| El agente rechaza la llave | La llave tiene frase de paso | Generarla con `-N ""` |
| `dind` no arranca: `timeout waiting for containerd` | Archivo PID viejo tras un apagado brusco | `docker compose up -d --force-recreate dind` |
| El `input` muestra `null` | `IMAGE_TAG` no está disponible al evaluar el mensaje | Usar `BUILD_NUMBER` |
| Smoke test en ABORTED | `timeout` aborta en lugar de fallar | Convertirlo en `error`, como hace `smokeTest` |
| `Expected a step` al usar `if` | No es válido directamente en `steps` | Envolverlo en `script { }` |

---

[Índice](../README.md)
