# <img src="iconos/documento.svg" width="28" alt=""> Preguntas de control y reflexión

## Preguntas de control

### Fase 1. ¿Por qué el agente usa DOCKER_HOST=tcp://dind:2375 en lugar de montar el socket de Docker del equipo?

Montar `/var/run/docker.sock` le da al pipeline control total del Docker del equipo, que en la práctica equivale a ser root en la máquina: un Jenkinsfile puede listar, borrar o arrancar cualquier contenedor, montar carpetas del equipo y escapar del aislamiento. Con `dind` los builds usan un motor propio, aislado y desechable: sus imágenes, contenedores y puertos (8081/8082) no se mezclan con los del equipo, y si algo sale mal se borra el volumen `dind_data` y listo. El costo es que `dind` corre en modo `privileged` y no comparte la caché de imágenes del equipo.

### Fase 2. ¿Qué riesgos tiene ejecutar builds directamente en el controlador? (al menos dos)

**1) Exposición de secretos y configuración.** El controlador guarda `JENKINS_HOME` con credenciales, llaves de cifrado y la configuración de todos los jobs; un pipeline que corre ahí (o un PR malicioso a un Jenkinsfile) puede leerlos y robarlos. **2) Estabilidad.** Un build que consume CPU, RAM o disco puede tumbar al controlador y detener la CI de todos los equipos. **3) Contaminación y escalada de privilegios.** Los builds comparten sistema de archivos y usuario con el servicio, y quien controle un job podría modificar otros jobs o plugins. Por eso el nodo integrado queda con 0 ejecutores y todo va al agente etiquetado.

### Fase 4. ¿Qué hace cada opción del bloque options? ¿Qué pasaría sin cleanWs() después de 50 builds?

- `skipDefaultCheckout(true)`: Jenkins no hace el checkout automático; la etapa Checkout lo hace de forma explícita y así se capturan `GIT_COMMIT` y demás variables.
- `timestamps()`: antepone la hora a cada línea del log.
- `timeout(30 min)`: aborta el build completo si se pasa de 30 minutos (evita builds colgados).
- `buildDiscarder(logRotator(numToKeepStr:'15'))`: conserva solo los últimos 15 builds y sus artefactos.
- `disableConcurrentBuilds()`: no permite dos ejecuciones simultáneas del mismo job; evita que se pisen contenedores y puertos de staging/producción.

Sin `cleanWs()` el workspace del agente se reutiliza y, tras 50 builds, acumula `.venv` (cientos de MB), `reports/` y cachés: se llena el disco, y los archivos viejos pueden hacer que un build pase o falle por restos de ejecuciones anteriores en lugar de por el código actual.

### Fase 5. ¿Qué cambia failFast true? ¿Diferencia entre FAILURE y UNSTABLE? ¿Cuál de los cuatro gates volverías UNSTABLE y por qué?

`failFast true` hace que, cuando una rama paralela falla, Jenkins aborte de inmediato las demás en lugar de esperar a que terminen: se ahorra tiempo y recursos y el desarrollador se entera antes (en la Evidencia 11, escenario 2, Pruebas y cobertura aparece interrumpida apenas falla Lint; Seguridad ya había terminado). El costo es que no se ven todos los problemas de una sola vez. **FAILURE** significa que una etapa falló y el pipeline se detiene (no se construye ni se despliega). **UNSTABLE** significa que el build terminó pero con problemas de calidad (por ejemplo pruebas con fallos reportados o warnings sobre un umbral); el pipeline continúa y se marca en amarillo. Volvería **UNSTABLE** el gate de **estilo (flake8)**: es el que menos riesgo funcional tiene y se puede corregir como deuda técnica sin bloquear una corrección urgente; seguridad, pruebas y cobertura deben seguir bloqueando porque protegen el comportamiento y la integridad del software.

### Fase 6. ¿Por qué no basta con publicar solo latest? ¿Qué problema resuelve guardar el SHA dentro de la imagen?

`latest` es una etiqueta móvil: cambia con cada publicación, así que no dice qué build ni qué commit corre en producción, no permite volver a una versión concreta (el rollback de la Fase 9 depende de una etiqueta inmutable como `2-c40f259`) y los despliegues dejan de ser reproducibles. Guardar el SHA (en la etiqueta `<BUILD>-<SHA>`, en la etiqueta OCI `org.opencontainers.image.revision` y en `APP_VERSION`, que devuelve `/health`) da trazabilidad completa: ante una falla en producción se sabe exactamente qué build y qué código están corriendo.

### Fase 8. ¿Qué ventaja tiene un webhook frente a que Jenkins revise el repositorio cada 5 minutos (polling)?

El webhook avisa en el instante del `push` (el build de develop arrancó segundos después de fusionar el PR) y solo cuando hay cambios; el polling añade hasta 5 minutos de espera y genera tráfico constante hacia el servidor Git aunque no haya nada nuevo, algo que escala mal con decenas de repositorios.

### Fase 9. Mientras el pipeline espera la aprobación, el agente sigue ocupado. ¿Qué problema genera con 5 equipos? ¿Cómo lo resolverías?

Como el `agent { label 'python' }` está a nivel de pipeline, el build conserva uno de los 2 ejecutores del agente durante todo el tiempo de espera (hasta 15 minutos). Con 5 equipos esperando aprobaciones se agotan los ejecutores y los builds de los demás se quedan en cola sin que nadie esté trabajando. Lo resolvería con `agent none` a nivel de pipeline, pidiendo agente solo en las etapas que lo necesitan y dejando la etapa de aprobación sin agente (el `input` espera en el controlador sin ejecutor); además, más agentes (idealmente efímeros) y un timeout corto para las aprobaciones.

## Preguntas de reflexión

### 1. ¿Integración continua, entrega continua o despliegue continuo?

Mi pipeline hace **integración continua** (cada push se prueba, se analiza con flake8 y bandit y se mide cobertura) y **entrega continua**: si pasa los gates, la imagen se publica con etiqueta trazable, se despliega a staging y se valida con un smoke test de cuatro chequeos. No es despliegue continuo porque la última puerta, «Aprobación a producción», la abre una persona (usuario aprobador, 15 minutos de límite). Para llegar a despliegue continuo le faltarían pruebas de integración y end-to-end contra staging, observabilidad (métricas y alertas) que decida el rollback sin intervención, estrategias de liberación gradual (canary o blue-green) y escaneo de vulnerabilidades de la imagen. El rollback automático ya existe, pero se dispara solo si el smoke test de producción falla.

### 2. Pipeline as code

Tener el Jenkinsfile en el mismo repositorio que la aplicación lo versiona junto con el código: cada cambio del pipeline pasa por commit y Pull Request, queda en el historial y se puede revertir (en las pruebas de falla agregué `SIMULAR_FALLA_PROD` a main y lo quité con `git revert`). Cada rama trae su propio pipeline, por eso feature/* omite el despliegue sin tocar Jenkins. Si el servidor se pierde, el job multibranch se recrea y todo vuelve a funcionar; en la interfaz web los pasos estarían escondidos en configuraciones sin revisión ni historial. Además, el pipeline y el código cambian de forma atómica: el arreglo del mensaje de aprobación viajó en un commit.

### 3. Orden de las etapas

Las etapas están ordenadas de lo más rápido y barato a lo más lento y caro (fail fast): flake8 y bandit tardan alrededor de un segundo y pytest unos segundos, mientras que construir la imagen, publicarla y desplegarla toma decenas de segundos y usa registro, red y puertos compartidos. Así un error de estilo, de seguridad o de pruebas se detecta en segundos sin gastar recursos. En el escenario 2 el build falló en 0.55 s en Lint y nunca llegó a Docker. Si la imagen se construyera antes de flake8, un simple import sin usar consumiría un build de imagen, ensuciaría el registro y ocuparía el agente y el motor dind, retrasando el feedback y a los demás equipos.

### 4. Si mañana hay 30 microservicios

Escalan bien la shared library (la lógica de smoke test, despliegue y notificación se cambia en un solo lugar y se puede versionar con `@Library('ci-lib@v1')`), el pipeline multibranch (descubre ramas y repos sin configuración manual) y el Jenkinsfile como código. No escalan un único agente fijo con 2 ejecutores (haría cola; necesitaría agentes efímeros o un pool), un solo motor dind con puertos fijos 8081/8082 (los servicios chocarían; haría falta un ambiente por servicio o un orquestador), un controlador sin alta disponibilidad, las credenciales globales compartidas y una librería «trusted» global sin pruebas ni versiones, donde un error afecta a los 30 pipelines a la vez.

### 5. Un escenario donde el smoke test detecta lo que las pruebas unitarias no

El escenario 5 lo demuestra: cambié el `CMD` del Dockerfile para escuchar en el puerto 5001. Las pruebas unitarias usan el `test_client` de Flask, así que pasaron; la imagen se construyó y se publicó sin error. Pero el contenedor desplegado no respondía en el 8081 y el smoke test falló por timeout, mostrando en el log que gunicorn escuchaba en 0.0.0.0:5001. Lo mismo pasaría con una dependencia que el `.dockerignore` deja fuera de la imagen, una variable de entorno faltante o un problema de permisos del usuario no-root: solo se ven con el contenedor real corriendo.

### 6. Qué cambiaría para usarlo en producción de verdad

(1) **TLS y autenticación en todo:** Gitea, Jenkins y un registro con usuario y certificado (hoy es HTTP y se usa `--insecure-registry` y dind sin TLS). (2) **Secretos y accesos:** contraseñas fuertes o SSO con roles mínimos (en el lab usé contraseñas simples), verificación de host key del agente en lugar de «Non verifying», rotación de tokens y un gestor de secretos. (3) **Aislamiento:** agentes efímeros y motores Docker sin `privileged` o rootless, y staging y producción en infraestructuras distintas (aquí comparten dind). (4) **Cadena de suministro:** versiones fijas de plugins e imágenes, escaneo de imágenes y firma, y revisión obligatoria de cambios a la shared library y al Jenkinsfile. (5) **Operación:** respaldo de jenkins_home, alta disponibilidad, retención en el registro y monitoreo.

---

[Índice](../README.md)
