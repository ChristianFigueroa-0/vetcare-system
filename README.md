# 🐾 VetCare System — Sistema Integral de Gestión Veterinaria (Microservicios)

Sistema distribuido para la gestión de clínicas veterinarias, citas médicas/estéticas de mascotas, expedientes clínicos veterinarios y reseñas de dueños, construido bajo una arquitectura de **microservicios**, **contenedores Docker**, **orquestación en Kubernetes**, **observabilidad**, **CI/CD** e **Ingeniería del Caos**.

![Status](https://img.shields.io/badge/Status-Activo-brightgreen)
![Django](https://img.shields.io/badge/Django-4.2.7-green)
![React](https://img.shields.io/badge/React-18-blue)
![Docker](https://img.shields.io/badge/Docker-Compose%20%26%20Hub-blue)
![Kubernetes](https://img.shields.io/badge/Kubernetes-Ready-326CE5)

---

## 🏗️ 1. División en Servicios Independientes

La aplicación está desacoplada en módulos independientes con bases de datos aisladas:

- **`frontend/` (React + Vite):** Interfaz web para dueños de mascotas y médicos veterinarios.
- **`backend/` (Django REST Framework):** API principal que gestiona usuarios, médicos veterinarios, sucursales, catálogo de servicios veterinarios, citas, historial clínico y reseñas.
- **`auth-service/` (Node.js + Express + JWT):** Microservicio independiente de autenticación y emisión de tokens JWT (Puerto `3000` interno / `8080` host).
- **`patients-service/` (Node.js + Express):** Microservicio independiente de gestión de mascotas y validación de tokens (Puerto `3001` interno / `8081` host).
- **Bases de datos PostgreSQL aisladas:** `auth_db` y `patients_db` (mascotas) desacopladas por servicio.

---

## 🐳 2. Contenerización con Docker

Cada microservicio cuenta con su propio `Dockerfile` optimizado y se orquesta en entorno local mediante `docker-compose.yml`:

```bash
docker-compose up --build -d
```

---

## ☸️ 3. Orquestación con Kubernetes

En la carpeta `/kubernetes` se encuentran los manifiestos listos para desplegar en clúster (Minikube, Kind o Docker Desktop Kubernetes):

- `auth-db.yaml` y `patients-db.yaml`: `PersistentVolumeClaim`, `Deployment` y `Service` para PostgreSQL.
- `auth-service.yaml` y `patients-service.yaml`: `Deployment` con múltiples réplicas, `livenessProbe` y `readinessProbe`.
- `ingress.yaml`: Enrutamiento HTTP hacia `/auth` y `/patients`.
- `hpa.yaml`: Auto-escalado horizontal (`HorizontalPodAutoscaler`) basado en uso de CPU.

---

## 🔗 4. Comunicación entre Microservicios y Seguridad (JWT)

- **Comunicación REST:** Consumo entre servicios mediante endpoints HTTP/JSON y enrutamiento por Ingress.
- **Autenticación y Autorización:** `auth-service` firma tokens **JWT** (`POST /login`) que son verificados mediante middleware en `patients-service` (`Authorization: Bearer <token>`), además de autenticación JWT en Django REST Framework.

---

## 📊 5. Monitorización y Observabilidad

El archivo `kubernetes/monitoring.yaml` despliega **Prometheus** configurado para recolectar métricas y verificar los endpoints `/health` de los microservicios en el puerto `30090`, complementado con el script `get_helm.sh` para el despliegue de dashboards con Grafana/Istio.

---

## ⚙️ 6. Automatización CI/CD

El pipeline en `.github/workflows/main.yml` automatiza con **GitHub Actions** la construcción (`docker buildx`) y publicación (`push`) de las imágenes Docker hacia Docker Hub cada vez que se realiza un `push` a la rama `main`.

---

## 📈 7. Diseño Escalable y Resiliente

- Réplicas múltiples configuradas por defecto (`replicas: 2`).
- Sondas de salud (`livenessProbe` y `readinessProbe`) para reiniciar contenedores que dejen de responder.
- `HorizontalPodAutoscaler` (`kubernetes/hpa.yaml`) para escalar de 2 a 5 pods automáticamente ante picos de tráfico.

---

## 💥 8. Ingeniería del Caos (Chaos Engineering)

En la carpeta `/chaos-engineering` se incluyen experimentos para validar la resiliencia del sistema:

- `pod-kill-experiment.yaml`: Experimento de **Chaos Mesh** que elimina pods aleatoriamente para comprobar la autorrecuperación del clúster.
- `network-delay-experiment.yaml`: Inyección de latencia de red (`500ms`) para evaluar tolerancia a fallos.
- `test-chaos.sh`: Script ejecutable para simular caídas y recuperación en entorno local.
