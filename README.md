# proyecto-ml-student-depression-devops

# Microservicio: Predicción de Depresión Estudiantil (MLOps / DevOps Pipeline)

> **Asignatura:** Ingeniería DevOps (DOY0101)  

> **Sección:** DOY0101-004D 

> **Institución:** Duoc UC  

> **Integrantes:** Abel Aravena, Benjamín Aravena

## Descripción del microservicio

Este microservicio corresponde a un modelo de Machine Learning desarrollado en una aisgnatura anterior, orientado a la detección de indicadores de depresión en estudiantes de educación superior. En esta primera fase del ciclo DevOps, se ha configurado la infraestructura base de control de versiones, flujos de trabajo colaborativos y un pipeline automatizado mediante GitHub Actions.

---

## Estrategia de ramificación 

Para este microservicio hemos elegido **Trunk-Based Development (TBD)** debido a las siguientes razones clave en un proyecto de Machine Learning:

- En modelos de Machine Learning y APIs, integrar cambios pequeños constantemente permite validar que el modelo, las dependencias y la API sigan funcionando sin romper el sistema.
- Optamos por el uso de ramas de corta duración, y así integramos cambios de forma fluida hacia la rama principal (main) sin sufrir colisiones de código masivas.
- TBD en futuras versiones también complementará directamente el flujo de Integración Continua (CI), ejecutando pruebas automáticas en cada **Pull Request** antes de fusionar.

---

### Commits convencionales 

Adoptamos el estándar **Conventional Commits** para garantizar la trazabilidad del código: 

-`feature:` Nuevas funcionalidades o endpoints (ej. `feature: agregar endpoint de predicción`). 

-`fix:` Corrección de errores o bugs (ej. `fix: corregir tipo de dato en entrada del modelo`). 

-`hotfix:` Corrección **urgente** de errores o bugs (ej. `hotfix: solución de login para usuarios`)

-`docs:` Cambios exclusivamente en documentación (ej. `docs: actualizar guía de instalación`). 

-`ci:` Cambios en la configuración de GitHub Actions (ej. `ci: agregar paso de pytest`). 

-`refactor:` Refactorización de código sin alterar la funcionalidad previa.

En los casos de uso, se preferirá el uso de descripciones **en inglés** para los commits.

### Ramas convencionales

Bajo la estrategia TBD (Trunk-Based Development), se trabajará con ramas temporales que posteriormente serán integradas (merge) al flujo main y eliminadas tras su uso.

Desde la última actualización de este documento (04-09-2026), el equipo ha llegado a un consenso y desde ahora se adopta formalmente la convención `caracteristica/descripcion-corta` para nombrar a estas ramas temporales (ej. `feature/app-web`). Se utilizan únicamente caracteres en minúscula, símbolos '/' y '-'.

### Documentación

Todo cambio referente a cómo se entiende, ejecuta y/o instala el proyecto será debidamente documentado en el archivo `CHANGELOG.md`, indicando la fecha del cambio, el tipo de cambio y una descripción clara.


# Student Depression Prediction API

API REST desarrollada con **FastAPI** y **Scikit-Learn** para predecir posibles casos de depresión estudiantil utilizando un modelo de Machine Learning entrenado previamente.

La aplicación se encuentra dockerizada para facilitar su despliegue en cualquier entorno.

---

## Funcionalidades

La API permite:

* Realizar predicciones individuales mediante JSON.
* Procesar datasets completos en formato CSV o XLSX.
* Aplicar automáticamente el pipeline de preprocesamiento utilizado durante el entrenamiento.
* Obtener probabilidades de depresión estudiantil.
* Descargar archivos con predicciones generadas.
* Ejecutarse dentro de un contenedor Docker.

---

## Tecnologías utilizadas

* Python 3.12
* FastAPI
* Uvicorn
* Pandas
* NumPy
* Scikit-Learn
* Category Encoders
* Joblib
* Streamlit
* Pytest
* Docker
* Streamlit
---

## Estructura del proyecto

```text
ml-student-depression-devops
│
├── .github/workflows/
│   └── ci-pipeline.yaml
│
├── api/
│   └── main.py
│
├── Request/
│   └── StudentRequest.py
│
├── frontend/
│   └── streamlit_app.py
│
├── src/
│   ├── model_utils.py
│   └── carga_csv.py
│
├── models/
│   ├── random_forest_model.pkl
│   └── preprocessor.pkl
│
├── data/
│   └── Student_Depression_Dataset_Prediction.csv
│
├── tests/
│   └── main_test.py
│
├── CHANGELOG.md
├── compose.yaml
├── Dockerfile
├── README.md
├── requirements.txt
└── sonar-project.properties
```

---

## Construcción de la imagen Docker

```bash
docker build -t student-depression-api .
```

---

## Ejecución del contenedor

```bash
docker run -p 8000:8000 student-depression-api
```

La API quedará disponible en:

```text
http://localhost:8000
```

---

## Documentación Swagger

FastAPI genera automáticamente documentación interactiva.

### Swagger UI

```text
http://localhost:8000/docs
```

### ReDoc

```text
http://localhost:8000/redoc
```

---

# Endpoints

## GET /

Verifica que la API esté operativa.

### Respuesta

```json
{
  "message": "Student Depression Prediction API",
  "status": "running",
  "version": "1.0.0"
}
```

---

## POST /predict

Realiza una predicción individual.

### Request Body

```json
{
  "Gender": "Male",
  "Age": 22,
  "Academic_Pressure": 4,
  "CGPA": 7.5,
  "Study_Satisfaction": 3,
  "Sleep_Duration": "5-6 hours",
  "Dietary_Habits": "Moderate",
  "Degree": "B.Tech",
  "Suicidal_Thoughts": "Yes",
  "Work_Study_Hours": 8,
  "Financial_Stress": 4,
  "Family_History_Mental_Illness": "Yes"
}
```

### Respuesta

```json
{
  "prediction": 1,
  "probability_depression": 0.8421
}
```

### Interpretación

| Valor | Significado                       |
| ----- | --------------------------------- |
| 0     | No presenta indicios de depresión |
| 1     | Posible caso de depresión         |

---

## POST /predict-file

Permite realizar predicciones masivas sobre datasets completos.

### Formatos soportados

* CSV (.csv)
* Excel (.xlsx)

### Ejemplo usando cURL

```bash
curl -X POST \
  "http://localhost:8000/predict-file" \
  -F "file=@Student_Depression_Dataset_Prediction.csv"
```

### Resultado

La API devuelve un archivo con dos columnas adicionales:

```text
Prediction
Probability_Depression
```

---

## Prueba rápida con Postman

### URL

```text
POST http://localhost:8000/predict
```

### Headers

```text
Content-Type: application/json
```

### Body (raw → JSON)

```json
{
  "Gender": "Female",
  "Age": 20,
  "Academic_Pressure": 5,
  "CGPA": 8.2,
  "Study_Satisfaction": 2,
  "Sleep_Duration": "Less than 5 hours",
  "Dietary_Habits": "Unhealthy",
  "Degree": "B.Sc",
  "Suicidal_Thoughts": "No",
  "Work_Study_Hours": 10,
  "Financial_Stress": 5,
  "Family_History_Mental_Illness": "No"
}
```

---

## Dependencias principales

```text
# Machine Learning y Datos
pandas==3.0.3
numpy==2.4.5
joblib==1.5.3
scikit-learn==1.9.0
category_encoders==2.8.1
shap==0.48.0

# API y Servidor
fastapi==0.162.0
uvicorn[standard]==0.35.0
pydantic==2.11.7

# Utilidades y Archivos
python-multipart==0.0.30
openpyxl==3.1.5

# Testing
pytest==8.3.4
pytest-cov==5.0.0
httpx==0.28.1

# Interfaz web y Parches
streamlit==1.66.1
pillow==13.0.0
requests==2.32.3
```

---

## Consideraciones

* El modelo Random Forest y el preprocesador se cargan una única vez al iniciar la API.
* Las predicciones utilizan exactamente el mismo pipeline empleado durante el entrenamiento.
* Los archivos CSV y XLSX deben contener las mismas columnas utilizadas durante la etapa de entrenamiento.
* Swagger se encuentra disponible automáticamente mediante FastAPI.
* El proyecto puede desplegarse en Docker, servidores Linux, servicios cloud o Kubernetes.

---

## Arquitectura de inferencia

```text
Request
   │
   ▼
FastAPI
   │
   ▼
StudentRequest
   │
   ▼
model_utils.py
   │
   ├── crear_dataframe_prediccion()
   ├── transformar_dataset()
   └── predecir_estudiante()
   │
   ▼
Preprocessor.pkl
   │
   ▼
RandomForestModel.pkl
   │
   ▼
Response JSON
```

---



## Pipeline de CI/CD, Monitoreo y Trazabilidad

Para automatizar la integración, validación y despliegue de la aplicación, el proyecto cuenta con un flujo de Integración Continua y Despliegue Continuo (CI/CD) orquestado mediante **GitHub Actions**. Este flujo integra herramientas de calidad de código, análisis de seguridad y monitoreo de infraestructura, permitiendo validar los cambios antes de su publicación y observar el comportamiento de la aplicación en producción.

### Arquitectura del Pipeline (`Student Depression CI/CD`)

El pipeline se encuentra definido en `.github/workflows/ci-pipeline.yaml` y se ejecuta automáticamente ante los eventos configurados para el repositorio. Consta de tres etapas principales:

**1. Pruebas y Calidad (`test`):**

- Configura el entorno de ejecución utilizando **Python 3.12** y optimiza la instalación de dependencias mediante caché de Pip.
- Ejecuta pruebas automatizadas con **Pytest**, generando reportes de cobertura mediante `pytest-cov` en formatos XML, HTML y consola.
- Publica la métrica de cobertura de pruebas (`TestCoverage`) en **AWS CloudWatch**, permitiendo realizar seguimiento de la evolución de la calidad del código.
- Ejecuta un análisis estático mediante **SonarCloud**, identificando problemas de calidad, vulnerabilidades, malas prácticas y/o deuda técnica.
- La ejecución de las validaciones críticas permite impedir que los cambios continúen hacia el despliegue cuando se detectan fallas.

**2. Escaneo de Seguridad y Dependencias (`security`):**

- Se ejecuta en paralelo con la etapa de pruebas.
- Utiliza **Snyk Open Source** para analizar las dependencias de Python e identificar vulnerabilidades conocidas.
- Aplica umbrales de severidad diferenciados para vulnerabilidades críticas y altas, permitiendo establecer distintos niveles de exigencia para la continuidad del pipeline.
- Construye la imagen Docker de la aplicación y ejecuta un análisis mediante **Snyk Container**, identificando vulnerabilidades presentes en la imagen y sus dependencias del sistema.
- Los hallazgos críticos interrumpen el flujo de ejecución, mientras que los controles no críticos pueden flexibilizarse mediante la variable de repositorio `ALLOW_NONCRITICAL_FAILURES`.

**3. Despliegue Continuo Automatizado a AWS EC2 (`deploy`):**

- Se ejecuta únicamente cuando los jobs de pruebas y seguridad finalizan correctamente y el evento corresponde a un `push` a la rama `main`.
- Utiliza conexiones seguras mediante SSH (`appleboy/ssh-action`) para conectarse a una instancia de **AWS EC2**.
- Actualiza el código fuente del repositorio en la instancia de destino.
- Valida la configuración y levanta los servicios utilizando **Docker Compose**.
- Ejecuta una verificación automatizada de salud mediante peticiones `curl` al endpoint principal de la API (`GET /`).
- Si la API no responde dentro del período de verificación, se recopilan los registros del contenedor y se interrumpe el proceso para detectar el problema, evitando considerar exitoso un despliegue que no se encuentra operativo.
- Publica la duración del despliegue (`DeploymentDuration`) en AWS CloudWatch para mantener un registro de los tiempos de despliegue.

---

### Monitoreo y Observabilidad con AWS CloudWatch

Para supervisar el comportamiento de la aplicación desplegada, se utiliza **AWS CloudWatch** como plataforma centralizada de monitoreo. La integración contempla métricas de infraestructura, registros de ejecución y métricas personalizadas generadas durante el pipeline CI/CD.

**1. Monitoreo de infraestructura mediante CloudWatch Agent**

Se instaló y configuró **Amazon CloudWatch Agent** en la instancia EC2 para recopilar métricas del servidor en intervalos de 60 segundos, permitiendo observar:

- **CPU:** utilización del procesador (esta métrica ya está disponible por defecto).
- **Memoria:** porcentaje de memoria utilizada.
- **Disco:** utilización del espacio disponible en los sistemas de archivos configurados.

Estas métricas permiten identificar posibles cuellos de botella y evaluar si los recursos asignados a la instancia son suficientes para mantener la aplicación operativa.

**2. Centralización de registros de la aplicación**

Se configuró CloudWatch Agent para recopilar los registros generados por Docker mediante sus archivos de log en formato JSON.

Los registros se envían al siguiente grupo de CloudWatch Logs:

`/student-depression/ec2/application`

La centralización permite consultar los registros HTTP generados por la aplicación, revisar respuestas y errores de ejecución y disponer de información para investigar comportamientos anómalos sin depender exclusivamente del acceso directo a la instancia EC2.

**3. Métricas personalizadas del pipeline CI/CD**

Además de las métricas de infraestructura, se implementaron métricas personalizadas en CloudWatch mediante AWS CLI y la integración con la instancia EC2.

| Métrica | Descripción | Utilidad |
| :--- | :--- | :--- |
| `TestCoverage` | Porcentaje de cobertura obtenido mediante Pytest. | Evaluar la evolución de la cobertura de pruebas y detectar posibles retrocesos en la validación del código. |
| `DeploymentDuration` | Tiempo requerido para completar el despliegue. | Identificar variaciones en los tiempos de publicación y posibles problemas en el proceso de despliegue. |
| `HealthCheckAvailability` | Disponibilidad registrada mediante verificaciones de salud de la aplicación. | Observar si la API responde correctamente y detectar interrupciones del servicio. |

**4. Dashboard de monitoreo**

Las métricas recopiladas se organizan en un dashboard personalizado de CloudWatch denominado `Dashboard_Servidor_DevOps`.

Este dashboard permite visualizar en un mismo espacio las métricas de infraestructura y los indicadores asociados al pipeline CI/CD, facilitando el seguimiento del estado general del servidor y del proceso de despliegue.

La combinación de métricas y registros permite complementar la información cuantitativa con evidencia de ejecución, facilitando la investigación de incidentes y la identificación de tendencias.

---

### Seguridad y Políticas de Cumplimiento

La seguridad del proyecto se aborda mediante controles automatizados durante la integración continua y restricciones sobre la administración del repositorio.

**1. Análisis automatizado de calidad y vulnerabilidades**

- **SonarCloud:** analiza estáticamente el código fuente para identificar problemas de calidad, vulnerabilidades y deuda técnica.
- **Snyk Open Source:** examina las dependencias del proyecto en busca de vulnerabilidades conocidas.
- **Snyk Container:** analiza la imagen Docker construida durante el pipeline para detectar riesgos en sus componentes y capas base.

Los análisis se ejecutan antes del despliegue, permitiendo detectar problemas de seguridad y calidad antes de que lleguen al entorno productivo.

**2. Control de acceso y protección de la rama principal**

Se establecen mecanismos de control sobre el repositorio para resguardar la integridad del código y la configuración del pipeline:

- Administración restringida de los permisos del repositorio, limitando quién puede modificar configuraciones críticas.
- Uso de reglas de protección de la rama `main` para establecer condiciones de integración y evitar modificaciones que no cumplan las políticas definidas.

Estos mecanismos buscan evitar que cambios no validados o modificaciones no autorizadas debiliten los controles de calidad y seguridad.

**3. Interrupción del pipeline ante fallas**

El pipeline utiliza condiciones de ejecución y dependencias entre jobs para impedir que un despliegue continúe cuando fallan validaciones críticas.

Entre los controles implementados se encuentran:

- Fallas en las pruebas automatizadas.
- Vulnerabilidades críticas detectadas por Snyk.
- Fallas en la construcción de la imagen Docker.
- Errores durante el despliegue o en la verificación de salud de la API.

La variable `ALLOW_NONCRITICAL_FAILURES` permite flexibilizar determinados controles, como el análisis de vulnerabilidades altas y SonarCloud. 

---

### Impacto en la Toma de Decisiones y Mejora Continua

La integración de herramientas de monitoreo, métricas y seguridad permite transformar los resultados de ejecución del pipeline y el comportamiento de la infraestructura en información útil para la toma de decisiones.

| Información recopilada | Decisión que permite fundamentar | Impacto en la mejora continua |
| :--- | :--- | :--- |
| Cobertura de pruebas (`TestCoverage`) | Identificar componentes con baja cobertura y priorizar la creación de pruebas adicionales. | Mejorar progresivamente la capacidad de detección de errores. |
| Análisis de SonarCloud | Priorizar correcciones de calidad, vulnerabilidades y deuda técnica. | Mantener un código más mantenible y confiable. |
| Reportes de Snyk | Determinar qué dependencias o componentes requieren actualización o corrección prioritaria. | Reducir la exposición a vulnerabilidades conocidas. |
| CPU, memoria y disco | Evaluar si la infraestructura dispone de recursos suficientes. | Anticipar problemas de capacidad y optimizar los recursos utilizados. |
| Registros de CloudWatch Logs | Investigar errores y comportamientos anómalos a partir de los registros de ejecución. | Facilitar el diagnóstico y reducir el tiempo de identificación de incidentes. |
| Duración del despliegue (`DeploymentDuration`) | Detectar aumentos en el tiempo requerido para publicar nuevas versiones. | Identificar oportunidades de optimización del pipeline. |
| Disponibilidad (`HealthCheckAvailability`) | Evaluar la continuidad del servicio y detectar interrupciones. | Mejorar la estabilidad y confiabilidad de la aplicación. |

En conjunto, estas herramientas permiten establecer un ciclo de retroalimentación continua: las pruebas y los análisis de seguridad validan los cambios antes de su publicación, mientras que CloudWatch permite observar el comportamiento de la aplicación y la infraestructura después del despliegue.

De esta manera, las decisiones de mantenimiento, corrección, optimización y evolución del sistema se fundamentan en resultados medibles y registros de ejecución, en lugar de depender exclusivamente de observaciones manuales.

---

# Despliegue en Amazon ECR y Amazon EKS

## 1. Amazon ECR – Elastic Container Registry

Amazon ECR almacena las imágenes Docker de la aplicación Student Depression para que Amazon EKS pueda utilizarlas durante el despliegue.

### Configuración

| Parámetro | Valor |
|---|---|
| Repositorio | `ecr-devops-1` |
| Arquitectura | `linux/amd64` |
| Imagen | `ecr-devops-1` |

### Publicación de imágenes

El pipeline de GitHub Actions construye y publica dos etiquetas:

- `latest`: última imagen publicada.
- `${GITHUB_SHA}`: versión asociada al commit de GitHub.

La publicación utiliza Docker Buildx y Amazon ECR Login.

**Consideraciones:**
- La imagen debe ser compatible con la arquitectura de los nodos EKS.
- El repositorio ECR debe existir previamente.
- Las credenciales AWS deben tener permisos para autenticarse y publicar imágenes.
- Se recomienda utilizar etiquetas SHA para identificar versiones y facilitar las reversiones.

## 2. Amazon EKS – Elastic Kubernetes Service

Amazon EKS administra los contenedores de la aplicación mediante Kubernetes.

### Configuración del clúster

| Parámetro | Valor |
|---|---|
| Clúster | `eks-devops-1` |
| Kubernetes | `1.37` |
| Modo de cómputo | EKS Auto Mode |
| Deployment | `student-depression` |
| Service | `student-depression-service` |
| Tipo de Service | `LoadBalancer` |
| Balanceador | Network Load Balancer (NLB) |

### Aplicación desplegada

El Deployment ejecuta la imagen almacenada en ECR y expone dos servicios:

| Servicio | Puerto |
|---|---:|
| FastAPI | 8000 |
| Streamlit | 8501 |

El Service de Kubernetes utiliza un Network Load Balancer para permitir el acceso externo a ambos servicios.

### Actualización del Deployment

GitHub Actions actualiza automáticamente la imagen del Deployment cuando se incorpora código a `main` y las pruebas y análisis de seguridad finalizan correctamente.

Comandos principales:

**Configurar acceso al clúster:**

```bash
aws eks update-kubeconfig \
  --region us-example-example \
  --name eks-devops-1
```

**Actualizar la imagen:**

```bash
kubectl set image deployment/student-depression \
  <nombre-contenedor>=DNS/ecr-devops-1:<GITHUB_SHA>
```

**Verificar el despliegue:**

```bash
kubectl rollout status deployment/student-depression \
  --timeout=300s
```

### Comandos de administración

```bash
# Consultar nodos
kubectl get nodes -o wide

# Consultar Pods
kubectl get pods -o wide

# Consultar Deployment
kubectl get deployment student-depression

# Consultar Service y LoadBalancer
kubectl get service student-depression-service

# Consultar endpoints
kubectl get endpoints student-depression-service

# Consultar logs
kubectl logs deployment/student-depression
```

## 3. Consideraciones importantes

- **Arquitectura:** construir las imágenes para `linux/amd64`, compatible con los nodos configurados para la aplicación.
- **Permisos IAM:** los nodos EKS deben poder descargar imágenes desde ECR. GitHub Actions necesita permisos para publicar imágenes y actualizar recursos del clúster.
- **Credenciales:** AWS Academy utiliza credenciales temporales. Se deben actualizar `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` y `AWS_SESSION_TOKEN` en GitHub cuando expiren.
- **Despliegue:** únicamente se realiza desde la rama `main`, después de superar las pruebas y los análisis de seguridad.
- **Disponibilidad:** el Service y el Network Load Balancer deben permanecer correctamente configurados para mantener el acceso externo.
- **Versionamiento:** utilizar el SHA del commit como etiqueta de imagen permite identificar qué versión está ejecutándose y facilita una reversión.
- **Persistencia:** las actualizaciones de la imagen no requieren crear nuevamente el clúster EKS ni el Service.

## 4. Resultado

Amazon ECR proporciona el almacenamiento centralizado de las imágenes Docker y Amazon EKS administra su ejecución mediante Kubernetes.

La integración con GitHub Actions automatiza la publicación de nuevas imágenes y la actualización de la aplicación, permitiendo mantener un proceso de despliegue controlado y reproducible.

---
### Garantía de Trazabilidad (Desarrollo a Producción)

La trazabilidad del sistema se asegura mediante mecanismos integrados durante las distintas etapas del ciclo DevOps:

| Etapa del ciclo | Mecanismo de trazabilidad | Herramienta / Estándar |
| :--- | :--- | :--- |
| Control de versiones | Historial de cambios asociado a ramas temporales y commits convencionales. | Git, Trunk-Based Development, Conventional Commits |
| Calidad de código | Reportes de pruebas, cobertura y análisis estático. | Pytest, SonarCloud, GitHub Actions |
| Seguridad | Resultados de análisis de vulnerabilidades en dependencias e imágenes Docker. | Snyk Open Source, Snyk Container |
| Despliegue cloud | Registro de la ejecución del despliegue y verificación de salud posterior. | AWS EC2, Docker Compose, SSH Actions |
| Monitoreo | Registro de métricas de infraestructura, métricas personalizadas y logs de aplicación. | AWS CloudWatch, CloudWatch Agent |
| Cumplimiento | Restricción de permisos administrativos y políticas de protección de la rama principal. | GitHub Repository Settings, Branch Protection Rules |

Esta integración permite mantener una relación entre los cambios realizados en el código, las validaciones ejecutadas, los resultados de seguridad y el comportamiento de la aplicación desplegada.