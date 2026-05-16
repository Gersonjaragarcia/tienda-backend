# Hogar & Arte - Backend API 
## 1. Introducción
Este proyecto forma parte de la evidencia GA7-220501096-AA5-EV03: Diseño y desarrollo de servicios web. Consiste en el desarrollo de una API REST robusta para gestionar el catálogo de una tienda de muebles y artesanías hechas a mano, permitiendo la integración de un frontend moderno con una base de datos relacional escalable.

---

## 2. Objetivo
Diseñar y codificar los servicios web (APIs) necesarios para soportar las funcionalidades de la tienda virtual, incluyendo la gestión del catálogo de productos, registro de usuarios, autenticación y procesamiento de formularios de contacto.

---

## 3. Tecnologías Utilizadas 🛠️
 - Lenguaje: Python 3.12+
 - Framework Principal: Django 5.xAPI 
 - Toolkit: Django REST Framework (DRF)
 - Base de Datos: PostgreSQL
 - Gestión de Entorno: Python Virtual Environments (venv)
 - Seguridad: Python-dotenv (Manejo de variables de entorno) y CORS Headers.

---

## 4. Estructura de Carpetas 📁
La arquitectura del proyecto sigue un patrón modular:
` ` `
tienda-backend/
├── api/                # Aplicación principal de la API
│   ├── migrations/     # Historial de cambios en la base de datos
│   ├── admin.py        # Configuración del panel administrativo
│   ├── models.py       # Definición de tablas (Productos, etc.)
│   ├── serializers.py  # Conversión de datos a formato JSON
│   ├── urls.py         # Rutas específicas de la API
│   └── views.py        # Lógica de los endpoints
├── config/             # Ajustes maestros del proyecto Django
│   ├── settings.py     # Configuración global (DB, Seguridad, Apps)
│   └── urls.py         # Enrutador principal del proyecto
├── env/                # Entorno virtual (No se sube a Git)
├── .env                # Variables sensibles (DB_NAME, SECRET_KEY)
├── .gitignore          # Archivos excluidos del versionamiento
├── manage.py           # Herramienta de comandos de Django
└── requirements.txt    # Listado de dependencias del proyecto

` ` `

---

## 5. Configuración del Proyecto 🚀

*Requisitos Previos*
 - 📋 PostgreSQL instalado y corriendo.
 - 📋 Python instalado.

*Pasos para ejecutar:*
1. **Clonar el repositorio:**

` ` `
git clone [URL_DEL_REPOSITORIO]
cd tienda-backend
` ` `

2. **Activar el entorno virtual:**
` ` `
source env/Scripts/activate
` ` `

3. **Instalar dependencias:**
` ` `
pip install -r requirements.txt
` ` `

4. **Configurar variables de entorno:**
Crear un archivo .env basado en los parámetros de tu PostgreSQL local (DB_NAME, DB_USER, DB_PASSWORD).

5. **Ejecutar migraciones:**

` ` `
python manage.py migrate
` ` `

6. **Iniciar el servidor:**
` ` `
python manage.py runserver

` ` `

---

##  Proyectos Relacionados
- tienda-frontend: Interfaz de usuario desarrollada en React + Vite.

---
## 6. Evidencias de Funcionamiento 📑
A continuación se presentan las capturas de pantalla que comprueban el correcto diseño, codificación y persistencia de los servicios web conectados a la base de datos PostgreSQL:

### A. Persistencia en Base de Datos (Panel de Administración)
Muestra los 8 productos iniciales (4 muebles y 4 artesanías) registrados con éxito en la base de datos.
![Panel de Administración de Django](img_README/Django_1.png)

### B. Catálogo Expuesto en Formato JSON (Endpoint API REST)
Comprobación del endpoint público respondiendo exitosamente en formato estructurado JSON.
![Endpoint de Productos JSON](img_README/Django_2.png)

### C. Procesamiento de Formulario de Contacto (Endpoint POST)
Comprobación del endpoint de contacto recibiendo datos desde el cliente y persistiendo el mensaje de forma exitosa en la base de datos (Retorna HTTP 201 Created).
![Endpoint de Contacto POST](img_README/api_contacto.png)

### D. Procesamiento de Formulario de Contacto (Endpoint POST)
Comprobación del endpoint de contacto recibiendo datos desde el cliente y persistiendo el mensaje de forma exitosa en la base de datos (Retorna HTTP 201 Created).
![Endpoint de Contacto POST](img_README/api_contacto_usuario.png)



