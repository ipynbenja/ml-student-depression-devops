# Registro de cambios

Todas las modificaciones notables de este proyecto serán documentadas en este archivo. Esto refiere a todo lo que afecte cómo se entiende, ejecuta y/o instala el proyecto.

## - 2026-08-28

### Añadido
- Se añadió documentación CHANGELOG.md para la documentación de cambios notables.
- Se añadió el archivo YAML para el workflow de Integración Continua (CI) que se ejecutará por cada push o pull request realizado a la rama main.

### Cambiado
- Se actualizó la documentación README.md para esta nueva versión del proyecto, donde el propósito es integrar prácticas de la cultura DevOps, se define nuevo objetivo, estrategia de ramas y commits.

## - 2026-08-31

### Añadido
- Se añadió un entorno de testing para realizar pruebas unitarias a la API utilizando `pytest` y `TestClient` para los endpoints de la API (`/`, `/predict` y `/predict-file`).
- Se esperará aprobación del docente para antes de integrar las pruebas en el workflow CI para su ejecución automática. 

### Cambiado
- Se añadieron filtros de exclusión (`paths-ignore`) en GitHub Actions para omitir la ejecución del pipeline en cambios exclusivos de documentación (para cualquier archvio .md)
- Actualizaciones pequeñas en .gitignore y requirements.txt para las pruebas unitarias

### Corregido
- Error en una fecha de este documento.

## - 2026-09-01

### Añadido
- Se añadió una interfaz web con streamlit (streamlit_app.py) para probar la API sin depender de Swagger o Postman, con un formulario para predicción individual y carga de archivos CSV/XLSX para predicción masiva.

- Se agregaron streamlit y requests a requirements.txt como dependencias de la interfaz web.

- Se añadió la dependencia shap==0.48.0 al archivo requirements.txt para permitir la interpretación de predicciones individuales del modelo Random Forest.

- Se añadió el endpoint POST /importancia-caso, destinado a obtener la importancia individual de las variables para un caso específico mediante SHAP.

- Se añadió una función para obtener explicaciones individuales de las predicciones utilizando shap.TreeExplainer.

### Cambiado
- Se actualizó la obtención de la importancia de las variables para considerar correctamente la estructura del modelo almacenado como un Pipeline, accediendo al modelo Random Forest mediante MODEL.named_steps["model"].

- Se actualizó el proceso de interpretación de variables para utilizar los nombres generados por el preprocesador mediante PREPROCESSOR.get_feature_names_out().

- Se amplió la respuesta de las predicciones individuales para incluir la probabilidad de depresión y la dirección del impacto de las variables identificadas mediante SHAP.

### Corregido
- Se corrigió el acceso a las características de importancia del Random Forest, debido a que el archivo random_forest_model.pkl contiene un Pipeline con el modelo almacenado en el paso model.

## - 2026-09-02

### Añadido

* Se agregó al archivo `streamlit_app.py` la capacidad de consumir el endpoint `POST /case-importance`, permitiendo mostrar en la interfaz web la importancia de las variables que influyeron en el análisis de un usuario.

### Cambiado

* Se refactorizó la ubicación del archivo `streamlit_app.py`, trasladándolo desde la raíz del proyecto a la carpeta `frontend`, con el objetivo de mejorar la organización de los componentes del proyecto.

* Se modificó la estructura del archivo `Dockerfile` para permitir la ejecución simultánea de la API mediante `main.py` y de la interfaz web mediante `streamlit_app.py`.

### Corregido

* Se eliminó una función importada en la API `main.py` que no estaba siendo utilizada.

* Se eliminó el archivo `test.py` de la carpeta `frontend`, debido a que no aportaba funcionalidad al proyecto.

## - 2026-10-23

### Añadido

- Se añadió el archivo `compose.yaml` para definir y gestionar los servicios de la aplicación mediante Docker Compose.

- Se incorporó la configuración para exponer los puertos `8000` y `8501`, correspondientes a la API FastAPI y a la interfaz web Streamlit, respectivamente.

### Cambiado

- Se actualizó el workflow de GitHub Actions para utilizar Docker Compose durante el despliegue de la aplicación en AWS EC2.

- Se modificó el archivo `.dockerignore` para excluir archivos y carpetas no necesarios o sensibles.

- Se incorporó la validación de la configuración de Docker Compose antes de ejecutar el despliegue.

- Se modificó el proceso de despliegue para detener los servicios anteriores, eliminar contenedores huérfanos y reconstruir e iniciar la aplicación mediante `docker compose up -d --build --remove-orphans`.

- Se añadió la verificación de los servicios desplegados y la visualización de los últimos registros de los contenedores.

- Se incorporó un mecanismo de concurrencia en el job de despliegue para evitar ejecuciones simultáneas sobre la misma instancia EC2.

### Corregido

- Se ajustó el proceso de despliegue para gestionar los servicios de la aplicación mediante Docker Compose, facilitando la actualización y administración de los contenedores en ejecuciones sucesivas del pipeline.

## - 2026-10-27

### Añadido

- Se incorporaron SonarCloud y Snyk en el workflow GitHub Actions para garantizar la calidad del código y la seguridad ante vulnerabilidades.

### Cambiado

- Para dar cumplimiento a los parámetros de seguridad asociados a Snyk, todas las dependencias indicadas en `requirements.txt` fueron modificadas por versiones seguras y FIJAS (todas mediante signo `==` en lugar de `>=`).

## - 2026-10-28

### Cambiado

- Tras varios intentos de prueba y error tras la incorporación de SonarCloud y Snyk, estos fueron configurados para omitir el bloqueo del pipeline en caso de fallas.

### Corregido

- Mal escrito `Dockerfile` en el pipeline CI/CD, fue corregido.

- Algunas dependencias resultaban incompatibles, principalmente en Streamlit y FastAPI, estas fueron actualizadas a las versiones 1.66.1 y 0.162.0, respectivamente.

## - 2026-10-29

### Añadido

- Se agregaron más pruebas unitarias que cubren casos de error/éxito y se ejecutan correctamente en el pipeline CI/CD, estas nuevas pruebas lograron un 86% de cobertura de código (según el reporte de pytest).

### Cambiado

- Se actualizó la documentación README.md para esta nueva versión del proyecto, describiendo el pipeline construido cómo garantiza la trazabilidad del código de desarrollo a producción.

- Se flexibilizaron las alertas de SonarCloud, configurando los criterios de aceptación directamente desde la consola de SonarQube Cloud. 

### Corregido

- Se corrigió una validación del endpoint `/predict-file`, con tal de evitar un 500 Internal Server Error cuando el archivo enviado es válido (CSV, XLSX), pero está vacío.

## - 2026-11-20

### Añadido
- Se incorporó el endpoint `health/` para verificar el estado del servidor y del microservicio.
- Se agregaron las dependencias **Boto3** y **Psutil** para la recolección y consulta de métricas del servidor.

### Corregido
- Se corrigieron referencias e importaciones inválidas requeridas para el funcionamiento del endpoint `health/` en `api/main.py`.

## - 2026-11-22

### Añadido

- Se incorporó la recopilación de registros de los contenedores Docker mediante CloudWatch Agent, permitiendo centralizar los logs de la aplicación en Amazon CloudWatch Logs.

- Se añadieron métricas personalizadas de monitoreo del pipeline CI/CD en CloudWatch, incluyendo cobertura de pruebas, duración del despliegue y disponibilidad de la aplicación.

- Se incorporaron reglas de protección para la rama `main`, junto con restricciones de acceso a la administración del repositorio y sus variables de configuración.

### Cambiado

- Se actualizó la configuración del agente CloudWatch para recopilar métricas de infraestructura y registros de la aplicación desde la instancia EC2.

- Se modificó el pipeline CI/CD para diferenciar las validaciones de seguridad críticas y de alta severidad mediante Snyk, incorporando un mecanismo de control para permitir o bloquear fallas no críticas.

- Se ajustó el manejo de errores en las etapas de pruebas, seguridad y despliegue para impedir la publicación de versiones cuando se producen fallas críticas.

## - 2026-12-07

### Cambiado

- Se actualizó el pipeline CI/CD para construir y publicar imágenes Docker en Amazon ECR y desplegar la aplicación en Amazon EKS.

- Se eliminó la capacidad del pipeline CI/CD para realizar despliegues en el entorno EC2.

## - 2026-12-10

### Añadido
- Se incorporó la publicación de métricas agregadas del clúster EKS y métricas agregadas de la aplicación para ser depslegadas en el Dashboard de Cloudwatch actual
- Se documentaron los comandos para consultar los registros de los pods y del Deployment mediante Kubernetes.


### Cambiado
- Se actualizó la documentación de la arquitectura de despliegue, reemplazando las referencias al despliegue sobre AWS EC2 por la infraestructura basada en Amazon ECR y Amazon EKS.
- Se actualizó la estructura del proyecto para incorporar el workflow secundario `monitoring_eks.yaml` y el script `src/publish_eks_metrics.py`.
- Se reorganizó la documentación de monitoreo y observabilidad para reflejar la utilización de métricas personalizadas de Kubernetes en AWS CloudWatch.
- Se actualizaron las instrucciones de administración del clúster y consulta de registros mediante `kubectl`.
- Se eliminaron de la documentación las referencias al monitoreo de infraestructura mediante CloudWatch Agent en EC2.
- Se retiró `HealthCheckAvailability` de la documentación de métricas personalizadas, al no formar parte de la implementación actual.
- Se eliminaron las referencias a la centralización de logs de Docker en el grupo `/student-depression/ec2/application`.

### Corregido
- Se corrigieron detalles en la documentación sobre versiones pasadas que no habían sido atendidos oportunamente.