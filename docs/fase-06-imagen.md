# <img src="iconos/caja.svg" width="28" alt=""> Fase 6. Imagen Docker versionada y registro

La etiqueta de la imagen es `<BUILD_NUMBER>-<SHA corto>`, por ejemplo `7-c49f9f8`. Así se sabe qué build y qué commit están corriendo.

```mermaid
flowchart LR
    C["Commit c49f9f8"] --> T["Etiqueta 7-c49f9f8"]
    B["Build 7"] --> T
    T --> I["docker build"]
    I --> R["registry:5000/tareas-api"]
    I --> V["APP_VERSION en /health"]
    I --> O["Label OCI image.revision"]
```

## Evidencia 6

![(a) Historial con el nombre personalizado «#N · sha» (main #1 · 9f3c953).](../evidencias/e6a_historial.png)

*(a) Historial con el nombre personalizado «#N · sha» (main #1 · 9f3c953).*

`http://localhost:8080/job/tareas-api/job/main/`

![(b) Etiquetas en el registro (build #1: 1-9f3c953 y latest).](../evidencias/e6b_registro.png)

*(b) Etiquetas en el registro (build #1: 1-9f3c953 y latest).*

`http://localhost:5001/v2/tareas-api/tags/list`

![(c) Artefacto imagen.txt archivado, build main #1.](../evidencias/e6c_imagen_txt.png)

*(c) Artefacto imagen.txt archivado, build main #1.*

`http://localhost:8080/job/tareas-api/job/main/1/artifact/reports/imagen.txt`

---

[Anterior: fase 5](fase-05-calidad.md) | [Índice](../README.md) | [Siguiente: fase 7](fase-07-staging.md)
