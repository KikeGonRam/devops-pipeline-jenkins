# <img src="iconos/codigo.svg" width="28" alt=""> Fase 3. Aplicación y repositorio en Gitea

API REST de tareas en Flask, en [tareas-api/](../tareas-api). Guarda los datos en memoria.

| Método | Ruta | Respuesta |
|---|---|---|
| GET | `/health` | Estado y versión desplegada |
| GET | `/api/tareas` | Lista de tareas |
| POST | `/api/tareas` | 201, o 400 si el título falta o pasa de 100 caracteres |
| GET | `/api/tareas/<id>` | Tarea, o 404 |
| PATCH | `/api/tareas/<id>/completar` | Marca la tarea como completada |
| DELETE | `/api/tareas/<id>` | 204, o 404 |
| GET | `/api/tareas/contador` | Totales (se agrega en la fase 8) |

Desde el navegador el repositorio está en `localhost:3000`; desde Jenkins, en `gitea:3000`, porque los contenedores se ven por nombre de servicio.

## Evidencia 3

![Repositorio equipo07/tareas-api con sus archivos.](../evidencias/e3a_gitea_repo.png)

*Repositorio equipo07/tareas-api con sus archivos.*

`http://localhost:3000/equipo07/tareas-api`

![Credenciales globales: agente-ssh y gitea-cred (el secreto aparece enmascarado).](../evidencias/e3b_credenciales.png)

*Credenciales globales: agente-ssh y gitea-cred (el secreto aparece enmascarado).*

`http://localhost:8080/manage/credentials/store/system/domain/_/`

---

[Anterior: fase 2](fase-02-jenkins.md) | [Índice](../README.md) | [Siguiente: fase 4](fase-04-primer-pipeline.md)
