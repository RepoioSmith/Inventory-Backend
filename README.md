# 📦 Inventory Management API

> Backend robusto y containerizado para la gestión de inventarios, desarrollado con **Flask**, **MongoDB** y **Docker**. Incluye un pipeline automatizado de **CI/CD** con GitHub Actions y despliegue en Render.

![Python](https://img.shields.io/badge/Python-3.9-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-2.0-green?style=for-the-badge&logo=flask)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue?style=for-the-badge&logo=docker)
![MongoDB](https://img.shields.io/badge/MongoDB-Atlas-green?style=for-the-badge&logo=mongodb)

---

## 📋 Tabla de Contenidos
- [Descripción](#-descripción)
- [Tecnologías](#-tecnologías)
- [Arquitectura](#-arquitectura)
- [Instalación Local](#-instalación-local)
- [Uso con Docker](#-uso-con-docker)
- [Documentación de la API](#-documentación-de-la-api)
- [CI/CD & Despliegue](#-ci-cd--despliegue)
- [Autor](#-autor)

---

## 📖 Descripción
Este proyecto es una API RESTful diseñada para gestionar productos en un sistema de inventario. Fue desarrollada como parte del curso de **Infraestructura y Cómputo en la Nube** para demostrar competencias en:
* Desarrollo de Microservicios "Stateless".
* Containerización de aplicaciones (Docker).
* Automatización de despliegues (DevOps).
* Conexión a bases de datos en la nube (DBaaS).

## 🛠 Tecnologías
* **Lenguaje:** Python 3.9
* **Framework:** Flask (Modular con Blueprints)
* **Base de Datos:** MongoDB Atlas (Nube)
* **Containerización:** Docker
* **Servidor WSGI:** Gunicorn (Producción)
* **CI/CD:** GitHub Actions
* **Hosting:** Render

## 🏗 Arquitectura
El proyecto sigue una estructura modular **MVC (Model-View-Controller)** para asegurar escalabilidad y limpieza de código:

```
text
inventory-backend/
├── app/
│   ├── models/       # Lógica de datos (Schemas)
│   ├── routes/       # Endpoints (Controladores)
│   └── utils/        # Conexión a DB (Singleton)
├── run.py            # Entry Point
├── Dockerfile        # Configuración de Imagen
└── requirements.txt  # Dependencias
```


### 💻 Instalación Local
Prerrequisitos
Python 3.9+

Cuenta en MongoDB Atlas (Connection String)

Pasos
Clonar el repositorio:
```
git clone [https://github.com/RepoioSmith/inventory-backend.git](https://github.com/RepoioSmith/inventory-backend.git)
cd inventory-backend
```

Crear entorno virtual e instalar dependencias:
```
python -m venv venv
.\venv\Scripts\Activate  # Windows
pip install -r requirements.txt
```

Configurar Variables de Entorno: Crea un archivo .env en la raíz y agrega tus credenciales:
```
MONGO_URI=mongodb+srv://<usuario>:<password>@cluster.mongodb.net/inventario_db
PORT=5000
```

Ejecutar la aplicación:
```
python run.py
```

## 🐳 Uso con Docker
Si prefieres ejecutar la aplicación aislada sin instalar Python localmente:

Construir la imagen:
```
docker build -t inventory-api .
```

Correr el contenedor:
```
docker run -d -p 5000:5000 --env-file .env --name mi-backend inventory-api
```

## 📡 Documentación de la API
```
GET	    /	            Health Check	            N/A
GET	    /api/products	Obtener todos los productos	N/A
POST	/api/products	Crear nuevo producto	    Ver abajo
```

Ejemplo JSON (POST)
```
{
    "sku": "LAP-GAMER-001",
    "nombre": "Laptop Gaming 16GB RAM",
    "cantidad": 10
}
```

## 🚀 CI/CD & Despliegue
Este repositorio cuenta con un pipeline de Integración y Despliegue Continuo (CI/CD) configurado en .github/workflows/ci_cd.yml.

Build & Test: Al hacer push a la rama main, GitHub Actions instala dependencias y verifica la integridad del código.

Deploy: Si las pruebas pasan, se dispara un Webhook a Render que actualiza el contenedor automáticamente en producción.

👤 Autor
Marco León Ingeniería en Tecnologías de la Información