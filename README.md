# API REST - Sistema de Gestión de Tareas

API REST desarrollada con FastAPI, PostgreSQL y autenticación JWT para la gestión de tareas.

## 🛠️ Tecnologías Utilizadas

- **Python 3.11.8**
- **FastAPI** - Framework web moderno y rápido
- **SQLAlchemy** - ORM para interacción con base de datos
- **PostgreSQL** - Base de datos relacional
- **Alembic** - Manejo de migraciones
- **JWT (python-jose)** - Autenticación basada en tokens
- **Bcrypt (passlib)** - Hash seguro de contraseñas
- **Pydantic** - Validación de datos
- **Docker & Docker Compose** - Contenedorización de PostgreSQL

## 📋 Requisitos Previos

- Python 3.11.8
- Docker y Docker Compose
- Git

## 🚀 Instalación y Configuración

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd technical-test-api
```

### 2. Crear y activar entorno virtual

```bash
python -m venv venv

# En Windows
venv\Scripts\activate

# En Linux/Mac
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Crear un archivo `.env` en la raíz del proyecto:

```env
# Database
DB_HOST=localhost
DB_PORT=5432
DB_NAME=technical_test
DB_USER=postgres
DB_PASSWORD=postgres

# JWT
SECRET_KEY=tu_clave_secreta_super_segura_cambiar_en_produccion
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 5. Levantar PostgreSQL con Docker

```bash
docker-compose up -d
```

Verificar que el contenedor esté corriendo:

```bash
docker-compose ps
```

### 6. Ejecutar migraciones

```bash
alembic upgrade head
```

Esto creará:
- Tabla de usuarios con un usuario inicial
- Tabla de tareas
- Índices optimizados

### 7. Ejecutar la aplicación

```bash
uvicorn app.main:app --reload
```

La API estará disponible en: `http://localhost:8000`

Documentación interactiva: `http://localhost:8000/docs`

## 👤 Usuario Inicial

El sistema crea automáticamente un usuario inicial mediante migraciones:

**Credenciales:**
- **Email:** `admin@example.com`
- **Password:** `admin123`

## 📚 Endpoints Disponibles

### Autenticación

#### POST /auth/login
Autenticación de usuario y obtención de token JWT.

**Request:**
```json
{
  "email": "admin@example.com",
  "password": "admin123"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Tareas (Requieren autenticación)

Todos los endpoints de tareas requieren el header:
```
Authorization: Bearer {token}
```

#### GET /tasks
Listar tareas con paginación.

**Query Parameters:**
- `page` (opcional, default: 1) - Número de página
- `page_size` (opcional, default: 10) - Tamaño de página
- `status` (opcional) - Filtrar por estado: pending, in_progress, done

**Response:**
```json
{
  "items": [
    {
      "id": 1,
      "title": "Tarea ejemplo",
      "description": "Descripción de la tarea",
      "status": "pending",
      "created_at": "2024-01-15T10:30:00",
      "updated_at": "2024-01-15T10:30:00"
    }
  ],
  "total": 1,
  "page": 1,
  "page_size": 10,
  "total_pages": 1
}
```

#### POST /tasks
Crear una nueva tarea.

**Request:**
```json
{
  "title": "Nueva tarea",
  "description": "Descripción opcional",
  "status": "pending"
}
```

**Response:** 201 Created
```json
{
  "id": 1,
  "title": "Nueva tarea",
  "description": "Descripción opcional",
  "status": "pending",
  "created_at": "2024-01-15T10:30:00",
  "updated_at": "2024-01-15T10:30:00"
}
```

#### GET /tasks/{task_id}
Obtener una tarea específica.

**Response:**
```json
{
  "id": 1,
  "title": "Tarea ejemplo",
  "description": "Descripción",
  "status": "pending",
  "created_at": "2024-01-15T10:30:00",
  "updated_at": "2024-01-15T10:30:00"
}
```

#### PUT /tasks/{task_id}
Actualizar una tarea completa.

**Request:**
```json
{
  "title": "Tarea actualizada",
  "description": "Nueva descripción",
  "status": "in_progress"
}
```

#### PATCH /tasks/{task_id}
Actualizar parcialmente una tarea.

**Request:**
```json
{
  "status": "done"
}
```

#### DELETE /tasks/{task_id}
Eliminar una tarea.

**Response:** 204 No Content

## 🧪 Ejemplos de Uso con cURL

### 1. Login
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@example.com","password":"admin123"}'
```

### 2. Crear Tarea
```bash
curl -X POST "http://localhost:8000/tasks" \
  -H "Authorization: Bearer {tu_token}" \
  -H "Content-Type: application/json" \
  -d '{"title":"Mi primera tarea","description":"Descripción","status":"pending"}'
```

### 3. Listar Tareas con Paginación
```bash
curl -X GET "http://localhost:8000/tasks?page=1&page_size=10" \
  -H "Authorization: Bearer {tu_token}"
```

### 4. Actualizar Estado de Tarea
```bash
curl -X PATCH "http://localhost:8000/tasks/1" \
  -H "Authorization: Bearer {tu_token}" \
  -H "Content-Type: application/json" \
  -d '{"status":"done"}'
```

### 5. Eliminar Tarea
```bash
curl -X DELETE "http://localhost:8000/tasks/1" \
  -H "Authorization: Bearer {tu_token}"
```

## 🗄️ Índices de Base de Datos

Se implementaron los siguientes índices para optimizar las consultas:

### Tabla Users
- `ix_users_email` - Índice único en email para login rápido
- `ix_users_id` - Índice en id (primary key)

### Tabla Tasks
- `ix_tasks_status` - Índice en status para filtrado eficiente
- `ix_tasks_created_at` - Índice en created_at para ordenamiento temporal
- `ix_tasks_id` - Índice en id (primary key)

**Justificación:**
- **email**: Las búsquedas de usuario por email son frecuentes en el login
- **status**: El filtrado por estado es una operación común en el listado
- **created_at**: Permite ordenamiento rápido de tareas por fecha de creación

## 🏗️ Arquitectura del Proyecto

```
technical-test-api/
├── app/
│   ├── api/
│   │   ├── __init__.py
│   │   ├── auth.py           # Endpoints de autenticación
│   │   └── tasks.py          # Endpoints CRUD de tareas
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py         # Configuración y variables de entorno
│   │   └── security.py       # JWT, hashing, dependencias de auth
│   ├── db/
│   │   ├── __init__.py
│   │   └── session.py        # Conexión y sesión de base de datos
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py           # Modelo SQLAlchemy User
│   │   └── task.py           # Modelo SQLAlchemy Task
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py           # Schemas Pydantic User
│   │   ├── task.py           # Schemas Pydantic Task
│   │   └── auth.py           # Schemas Pydantic Auth
│   ├── services/
│   │   ├── __init__.py
│   │   ├── auth_service.py   # Lógica de autenticación
│   │   └── task_service.py   # Lógica de negocio de tareas
│   └── main.py               # Punto de entrada de la aplicación
├── alembic/
│   ├── versions/
│   │   └── xxxx_initial.py   # Migración inicial
│   ├── env.py
│   └── alembic.ini
├── docker-compose.yml
├── requirements.txt
├── .env
├── .env.example
└── README.md
```

## 🔒 Seguridad Implementada

1. **Contraseñas hasheadas** con bcrypt (10 rounds)
2. **JWT** con expiración configurable
3. **Validación de tokens** en endpoints protegidos
4. **Validación de esquemas** con Pydantic
5. **Manejo de errores HTTP** apropiados (400, 401, 404, 422)

## 🔄 Gestión de Estado de Tareas

Estados válidos: `pending`, `in_progress`, `done`

Las transiciones son libres, el usuario puede cambiar de cualquier estado a otro.

## 📝 Decisiones Técnicas

### 1. Identificación de Usuario por Email
Se eligió email como identificador único en lugar de username porque es más común en aplicaciones modernas y reduce la fricción en el registro.

### 2. Paginación Offset-Based
Se implementó paginación tradicional (page/page_size) por su simplicidad y porque es suficiente para el volumen esperado. Para datasets masivos, se recomendaría cursor-based pagination.

### 3. Soft Delete vs Hard Delete
Se implementó hard delete para simplicidad. En producción se recomienda soft delete con un campo `deleted_at`.

### 4. PATCH vs PUT
Se implementaron ambos para flexibilidad:
- PUT: Reemplaza completamente el recurso
- PATCH: Actualización parcial (más común en apps reales)

### 5. Usuario Inicial en Migración
Se crea automáticamente en la migración inicial para que el sistema sea funcional desde el primer momento sin intervención manual.

## 🧹 Mantenimiento

### Detener PostgreSQL
```bash
docker-compose down
```

### Reiniciar Base de Datos
```bash
docker-compose down -v  # Elimina volúmenes
docker-compose up -d
alembic upgrade head
```

### Crear Nueva Migración
```bash
alembic revision --autogenerate -m "descripcion_cambio"
alembic upgrade head
```

## 🐛 Troubleshooting

### Error: "Connection refused"
Verificar que PostgreSQL esté corriendo:
```bash
docker-compose ps
```

### Error: "Table doesn't exist"
Ejecutar migraciones:
```bash
alembic upgrade head
```

### Error: "Invalid token"
El token JWT expiró. Volver a hacer login para obtener uno nuevo.

## 📄 Licencia

MIT

## 👨‍💻 Autor

Desarrollado como prueba técnica para Backend Python Developer.
