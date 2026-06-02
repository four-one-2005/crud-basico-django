# 🎬 MFlix CRUD — Sistema de Gestión para Base de Datos Distribuidas (MongoDB Atlas)

¡Bienvenido al documento de documentación técnica completa del proyecto **MFlix CRUD**! Este sistema fue diseñado e implementado como un panel de control administrativo premium para interactuar en tiempo real con el famoso dataset **sample_mflix** alojado de manera distribuida en **MongoDB Atlas**.

El desarrollo destaca por utilizar el framework **Django** en el backend pero **prescindiendo por completo del ORM relacional tradicional**. En su lugar, se implementó una integración directa y nativa utilizando el controlador oficial **PyMongo**, lo que demuestra cómo gestionar bases de datos NoSQL/documentales de alto volumen con un rendimiento óptimo y consultas optimizadas.

---

## 📁 1. Arquitectura y Estructura del Proyecto

El proyecto está estructurado siguiendo las mejores prácticas de Django, dividiendo las responsabilidades en aplicaciones modulares altamente acopladas a las colecciones de MongoDB:

```text
CRUD BASICO/
│
├── core/                       # Núcleo del sistema y conectores
│   └── db.py                   # Singleton para la conexión a MongoDB (PyMongo)
│
├── crud_mflix/                 # Configuración principal de Django
│   ├── settings.py             # Configuración del entorno, apps y huso horario
│   └── urls.py                 # Ruteador raíz del sistema
│
├── movies/                     # App del módulo de Películas (Colección: movies)
│   ├── forms.py                # Formularios nativos de Django para validación
│   ├── urls.py                 # Rutas de películas (/movies/*)
│   └── views.py                # Lógica del CRUD y Dashboard estadístico
│
├── comments/                   # App de Comentarios (Colección: comments)
│   ├── forms.py                # Estructuración y validación de comentarios
│   ├── urls.py                 # Rutas de comentarios (/comments/*)
│   └── views.py                # Lógica del CRUD y relaciones ObjectId
│
├── users_app/                  # App de Usuarios (Colección: users)
│   ├── forms.py                # Formularios para altas y ediciones de usuarios
│   ├── urls.py                 # Rutas de usuarios (/users/*)
│   └── views.py                # Lógica de gestión y chequeo de emails duplicados
│
├── theaters/                   # App de Teatros/Cines (Colección: theaters)
│   ├── forms.py                # Formulario especializado en estructuras anidadas y GeoJSON
│   ├── urls.py                 # Rutas de cines (/theaters/*)
│   └── views.py                # Lógica del CRUD con parseo de objetos anidados
│
├── templates/                  # Directorio global de Plantillas HTML
│   ├── base.html               # Plantilla maestra con el Layout, CSS (Dark Theme) y JS reactivo
│   ├── home.html               # Vista del Dashboard Principal
│   ├── confirm_delete.html     # Ventana modal de confirmación de borrado genérica
│   ├── movies/                 # Plantillas específicas del módulo de Películas
│   ├── comments/               # Plantillas específicas del módulo de Comentarios
│   ├── users/                  # Plantillas específicas del módulo de Usuarios
│   └── theaters/               # Plantillas específicas del módulo de Teatros
│
├── .env                        # Variables de entorno y llaves secretas (Ignorado en Git)
├── manage.py                   # Gestor de comandos de Django
└── requirements.txt            # Dependencias del sistema
```

---

## 🔌 2. Conectividad y Capa de Datos (`core/db.py`)

Para garantizar la eficiencia en entornos de bases de datos distribuidas y evitar la recreación de sockets TCP/IP con cada petición HTTP, se implementó el **Patrón Singleton** en la conexión del cliente:

```python
from pymongo import MongoClient
from django.conf import settings

_client = None

def get_db():
    global _client
    if _client is None:
        # Se levanta la conexión utilizando la URI segura cargada desde el entorno (.env)
        _client = MongoClient(settings.MONGO_URI)
    return _client[settings.MONGO_DB]
```

### Variables de Entorno (`.env`)
El archivo de configuración maneja de manera segura las credenciales de conexión distribuida hacia MongoDB Atlas:
- `MONGO_URI`: Cadena de conexión con soporte SRV (`mongodb+srv://...`) para balanceo de carga automático del cluster de MongoDB Atlas.
- `MONGO_DB`: Nombre de la base de datos (`sample_mflix`).
- `SECRET_KEY`: Llave de seguridad criptográfica de Django.
- `DEBUG`: Bandera booleana de depuración (activa en modo de desarrollo).

---

## 🧭 3. Mapa Completo de Rutas del Sistema

A continuación se presenta la tabla detallada de todas las rutas registradas en el sistema, la vista que las procesa y su función de negocio:

| Ruta del Navegador | Nombre de la Ruta (Django) | Vista Responsable (`views.py`) | Acción de Negocio / Descripción |
| :--- | :--- | :--- | :--- |
| **Página Principal y Dashboard** | | | |
| `GET /` | `'home'` | `movies.views.dashboard` | Dashboard analítico en tiempo real. Muestra el conteo exacto de las colecciones de la base de datos distribuida y un carrusel de películas recomendadas. |
| **Módulo de Películas (`movies`)** | | | |
| `GET /movies/` | `'movie_list'` | `movies.views.movie_list` | Listado paginado (20 por página) con barra de búsqueda rápida por coincidencia parcial de títulos (`$regex` insensible a mayúsculas). |
| `GET /movies/new/` \| `POST /movies/new/` | `'movie_create'` | `movies.views.movie_create` | Renderiza el formulario para añadir una nueva película y procesa la inserción del documento. |
| `GET /movies/<str:movie_id>/` | `'movie_detail'` | `movies.views.movie_detail` | Detalle extendido de la película y listado en cascada de los últimos 10 comentarios vinculados mediante `$match` de `ObjectId`. |
| `GET /movies/<str:movie_id>/edit/` \| `POST /movies/<str:movie_id>/edit/` | `'movie_edit'` | `movies.views.movie_edit` | Carga los datos actuales en el formulario y procesa la actualización de campos mediante `$set`. |
| `GET /movies/<str:movie_id>/delete/` \| `POST /movies/<str:movie_id>/delete/` | `'movie_delete'` | `movies.views.movie_delete` | Pantalla de confirmación y eliminación definitiva del documento en la colección. |
| **Módulo de Comentarios (`comments`)** | | | |
| `GET /comments/` | `'comment_list'` | `comments.views.comment_list` | Listado paginado de opiniones ordenadas cronológicamente con búsqueda por nombre de usuario. |
| `GET /comments/new/` \| `POST /comments/new/` | `'comment_create'` | `comments.views.comment_create` | Creación de comentarios vinculados a un identificador de película válido. |
| `GET /comments/<str:comment_id>/edit/` \| `POST /comments/<str:comment_id>/edit/` | `'comment_edit'` | `comments.views.comment_edit` | Edición del contenido, nombre o email del autor del comentario. |
| `GET /comments/<str:comment_id>/delete/` \| `POST /comments/<str:comment_id>/delete/` | `'comment_delete'` | `comments.views.comment_delete` | Eliminación definitiva de un comentario. |
| **Módulo de Usuarios (`users_app`)** | | | |
| `GET /users/` | `'user_list'` | `users_app.views.user_list` | Panel de control de usuarios. Buscador integrado por nombre o dirección de correo electrónico (`$or` query). |
| `GET /users/new/` \| `POST /users/new/` | `'user_create'` | `users_app.views.user_create` | Creación de nuevos usuarios con control de duplicidad de emails a nivel de código de aplicación. |
| `GET /users/<str:user_id>/edit/` \| `POST /users/<str:user_id>/edit/` | `'user_edit'` | `users_app.views.user_edit` | Permite actualizar el nombre, correo y/o la contraseña del usuario de manera segura. |
| `GET /users/<str:user_id>/delete/` \| `POST /users/<str:user_id>/delete/` | `'user_delete'` | `users_app.views.user_delete` | Remueve la credencial y perfil del usuario de la base de datos. |
| **Módulo de Teatros / Cines (`theaters`)** | | | |
| `GET /theaters/` | `'theater_list'` | `theaters.views.theater_list` | Listado de establecimientos con buscador por ciudad. |
| `GET /theaters/new/` \| `POST /theaters/new/` | `'theater_create'` | `theaters.views.theater_create` | Carga y procesa una nueva sala cinematográfica estructurando esquemas anidados de GeoJSON. |
| `GET /theaters/<str:theater_id>/edit/` \| `POST /theaters/<str:theater_id>/edit/` | `'theater_edit'` | `theaters.views.theater_edit` | Carga los datos desanidados en el formulario y los re-estructura en formato anidado para la base de datos. |
| `GET /theaters/<str:theater_id>/delete/` \| `POST /theaters/<str:theater_id>/delete/` | `'theater_delete'` | `theaters.views.theater_delete` | Eliminación de registros de cines. |

---

## 🎨 4. Diseño Estético Premium e Interfaz de Usuario (UX)

Uno de los logros más importantes del proyecto es su interfaz visual moderna, responsiva y viva, inspirada en las mejores prácticas de la web actual:

### 🌗 Paleta de Colores Curada (Tema Dark Slated-Emerald)
Se implementaron variables personalizadas de CSS (`:root`) para definir una identidad única asociada al desarrollo moderno y a las marcas tecnológicas:
- **Fondo Primario (`--bg-primary`):** `#0f172a` (un tono azul noche profundo y elegante que reduce la fatiga visual).
- **Fondo de Componentes (`--bg-secondary` y `--bg-card`):** `#1e293b` (gris pizarra oscuro con bordes sutiles en `#334155` que le confieren profundidad de capas).
- **Color de Acento Principal (`--accent`):** `#00ed64` (Verde Neón Oficial de MongoDB que le da vida a elementos clave, botones de acción primarios y badges de estado activo).
- **Tipografía Premium:** Se enlazó **Google Fonts (Inter)**, ofreciendo letras legibles y elegantes, alejándose de las tipografías nativas del navegador.

### ✨ Micro-animaciones e Interactividad
- **Efectos Hover en Botones y Tarjetas:** Las tarjetas de estadísticas en el Dashboard y las portadas del listado de películas tienen transiciones suaves (`transition: all 0.2s ease`). Al pasar el cursor, se elevan ligeramente en el eje Y (`translateY(-3px)`) y cambian su color de borde al verde de acento o al color temático de la colección.
- **Badge Dinámico de Conexión:** En la barra superior (Topbar) brilla de manera sutil un indicador de conexión que simula un estado "Online/Live" mediante una animación de pulsación infinita (`@keyframes pulse`), recordando que el CRUD se conecta en tiempo real al clúster en la nube.

### 🖼️ Gestión Inteligente de Posters (Cinema Fallbacks)
Dado que muchos registros antiguos en bases de datos de prueba contienen URLs de imágenes caídas o no disponen de póster, se diseñó una solución con doble sistema de contingencia implementada en JavaScript:
1. **Fallback por CDN de Unsplash:** Si la URL de la película falla al cargar, el evento `onerror` del navegador llama a un algoritmo hash que selecciona de forma balanceada un hermoso póster conceptual cinematográfico desde una galería CDN de alta definición.
2. **Generador Matemático de Degradados:** Si el CDN fallara, el sistema oculta la etiqueta `<img>` y activa un contenedor con degradados CSS únicos generados a partir de una función matemática que convierte las letras del título de la película en un índice numérico (`hash.charCodeAt`), renderizando un póster minimalista con el título centrado y tipografía estilizada. **¡La interfaz nunca muestra un icono de imagen rota!**

### 💬 Mensajería del Sistema (Alerts Dinámicos)
Los mensajes del sistema (creación exitosa, actualizaciones y eliminaciones de registros) se renderizan en banners estilizados dentro del flujo de trabajo y cuentan con un autodesvanecimiento progresivo programado en JS: se desvanecen automáticamente tras 4 segundos ajustando su opacidad de manera fluida antes de ser removidos del DOM.

---

## 🧠 5. Detalles de la Lógica y Operaciones MongoDB NoSQL

A diferencia del desarrollo habitual con bases de datos relacionales, aquí se manejaron directamente conceptos nativos de MongoDB mediante PyMongo:

### Convertidor de Identificadores (`_fix_id`)
MongoDB maneja la clave primaria bajo el tipo de dato especializado `ObjectId` de la especificación BSON, la cual no es serializable directamente por los motores de plantillas de Django. Se implementó una función utilitaria en cada módulo para normalizar estos IDs de manera limpia:
```python
def _fix_id(doc):
    """Convierte el campo '_id' de ObjectId a string y lo expone como 'id'."""
    if doc and '_id' in doc:
        doc['id'] = str(doc['_id'])
        del doc['_id']
    return doc
```

### Relaciones a nivel de Aplicación mediante `ObjectId`
Para ligar comentarios con películas sin tener tablas relacionales con restricciones físicas de claves foráneas, la aplicación asocia el campo `movie_id` como un `ObjectId` directamente en las inserciones y consultas:
- En la consulta del detalle de la película (`movie_detail`), se extraen los comentarios asociados haciendo un barrido filtrado por el ID de la película:
  ```python
  comments = list(db.comments.find({'movie_id': ObjectId(movie_id)}).sort('date', -1).limit(10))
  ```

### Estructuras de Documentos Anidados (Teatros/Cines)
La colección `theaters` contiene información geográfica y de localización anidada en subdocumentos (Address y GeoJSON Point). Las operaciones de lectura y escritura demuestran el control de estos niveles:
- **Guardado de un nuevo registro:**
  ```python
  doc = {
      'theaterId': data.get('theater_id'),
      'location': {
          'address': {
              'street1': data['street1'],
              'city': data['city'],
              'state': data['state'],
              'zipcode': data.get('zipcode', ''),
          },
          'geo': {
              'type': 'Point',
              'coordinates': [
                  data.get('longitude') or 0,
                  data.get('latitude') or 0,
              ]
          }
      }
  }
  db.theaters.insert_one(doc)
  ```
- **Edición (Modificación parcial con `$set`):**
  ```python
  update = {
      'theaterId': data.get('theater_id'),
      'location.address.street1': data['street1'],
      'location.address.city': data['city'],
      'location.address.state': data['state'],
      'location.address.zipcode': data.get('zipcode', ''),
      'location.geo.coordinates': [
          data.get('longitude') or 0,
          data.get('latitude') or 0,
      ],
  }
  db.theaters.update_one({'_id': ObjectId(theater_id)}, {'$set': update})
  ```

---

## 🛠️ 6. Guía de Ejecución y Despliegue en Entorno Local

Si deseas levantar el sistema desde cero en cualquier computadora o entorno escolar, sigue estos sencillos pasos:

1. **Clonar o descargar la carpeta del proyecto** en tu equipo.
2. **Crear y activar un entorno virtual de Python** para aislar las dependencias:
   ```powershell
   # En Windows:
   python -m venv .venv
   .venv\Scripts\activate
   ```
3. **Instalar las dependencias oficiales** listadas en `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```
4. **Configurar el archivo `.env`** en la raíz del proyecto agregando tus credenciales de MongoDB Atlas:
   ```env
   MONGO_URI=mongodb+srv://tu_usuario:tu_clave@tu_cluster.mongodb.net/?retryWrites=true&w=majority
   MONGO_DB=sample_mflix
   SECRET_KEY=django-insecure-tu-clave-secreta
   DEBUG=True
   ```
5. **Ejecutar el servidor local de Django:**
   ```bash
   python manage.py runserver
   ```
6. **Abrir tu navegador preferido** e ingresar a la dirección: `http://127.0.0.1:8000/`

---

### 🌟 Conclusión
El proyecto **MFlix CRUD** representa una solución robusta y un ejemplo impecable de arquitectura híbrida, combinando la facilidad y el enrutamiento ágil de Django con la potencia flexible y de distribución global que ofrece MongoDB Atlas. Su interfaz oscura premium y la gestión inteligente de elementos dinámicos aseguran no solo la operatividad de los datos distribuidos, sino también una experiencia visual sobresaliente.
