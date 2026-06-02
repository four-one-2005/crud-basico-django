# 🎬 MFlix CRUD — Panel de Administración Premium para MongoDB Atlas

¡Bienvenido al repositorio de **MFlix CRUD**! Este es un panel de control administrativo premium y moderno diseñado para interactuar en tiempo real con el conjunto de datos distribuidos **sample_mflix** alojado en **MongoDB Atlas**.

El proyecto destaca por utilizar **Django** en el backend, pero **prescindiendo por completo del ORM relacional tradicional**. En su lugar, se conecta directamente mediante **PyMongo**, demostrando cómo gestionar colecciones documentales NoSQL de alta escala de manera eficiente.

---

## 🚀 Características Clave

* 🔌 **Conectividad Directa PyMongo:** Integración nativa mediante el patrón Singleton para conexiones optimizadas y sin sobrecarga de sockets.
* 🌗 **Diseño de Interfaz Premium:** Tema oscuro estilizado (*Slate-Emerald*) con variables CSS avanzadas, diseño responsive y micro-animaciones.
* 🖼️ **Cinema Fallbacks:** Sistema inteligente de imágenes rotas en JavaScript que carga pósters conceptuales de Unsplash o genera degradados matemáticos únicos basados en el título de la película.
* 🗺️ **Soporte GeoJSON:** Gestión de estructuras de datos anidadas y coordenadas geográficas para el módulo de salas de cine (*theaters*).
* 📝 **Validación Robusta:** Formularios de Django conectados a validaciones personalizadas a nivel de aplicación (ej. detección de correos duplicados en MongoDB).

---

## 🛠️ Tecnologías Utilizadas

* **Backend:** Python 3.x, Django
* **Base de Datos NoSQL:** MongoDB Atlas, PyMongo (controlador oficial)
* **Frontend:** HTML5 Semántico, CSS3 Personalizado (Custom Properties), JavaScript (Vanilla)
* **Configuración:** Python-Decouple (gestión de archivos `.env`)

---

## 💻 Guía Rápida de Instalación

Sigue estos sencillos pasos para levantar el proyecto localmente:

1. **Clona el repositorio** en tu computadora.
2. **Crea y activa tu entorno virtual** de Python:
   ```bash
   python -m venv .venv
   # Actívalo:
   # En Windows (PowerShell): .venv\Scripts\Activate.ps1
   # En Linux/Mac: source .venv/bin/activate
   ```
3. **Instala las dependencias necesarias:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configura tus variables de entorno:**
   Crea un archivo llamado `.env` en la raíz del proyecto y copia la siguiente estructura con tus credenciales:
   ```env
   MONGO_URI=mongodb+srv://<USUARIO>:<CONTRASEÑA>@<CLUSTER_URL>/
   MONGO_DB=sample_mflix
   SECRET_KEY=django-insecure-tu-clave-secreta
   DEBUG=True
   ```
5. **Ejecuta el servidor de desarrollo:**
   ```bash
   python manage.py runserver
   ```
6. Abre tu navegador en [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

---

## 📚 Documentación Técnica Detallada

Para comprender a fondo la arquitectura, el mapa completo de rutas y los detalles de implementación de las consultas NoSQL, consulta nuestra [Documentación Técnica Técnica Completa (DOCUMENTACION.md)](./DOCUMENTACION.md).

---

*Desarrollado para la materia de Base de Datos Distribuidas — 5° Semestre.*
