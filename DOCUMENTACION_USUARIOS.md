# CRUD de Usuarios - Documentación

## 📋 Descripción
Sistema completo de gestión de usuarios con autenticación y control de roles. Incluye tanto el backend en Python/FastAPI como el frontend en Vue.js.

## 🗄️ Estructura de la Base de Datos

### Tabla: `usuarios`

```sql
CREATE TABLE usuarios (
    id INT IDENTITY(1,1) PRIMARY KEY,
    usuario VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    rol VARCHAR(20) NOT NULL DEFAULT 'usuario',
    estado BIT NOT NULL DEFAULT 1,
    fecha_creacion DATETIME NOT NULL DEFAULT GETDATE()
)
```

### Campos:
- **id**: Identificador único (auto-incrementado)
- **usuario**: Nombre de usuario único (50 caracteres máximo)
- **email**: Correo electrónico único (100 caracteres máximo)
- **password_hash**: Hash SHA256 de la contraseña
- **rol**: Rol del usuario (admin, moderador, usuario)
- **estado**: 1 = activo, 0 = inactivo
- **fecha_creacion**: Fecha y hora de creación automática

## 🔧 Instalación

### 1. Crear la tabla en SQL Server

Ejecuta el script SQL proporcionado:
```
crear_tabla_usuarios.sql
```

O ejecuta manualmente en SQL Server Management Studio:
```sql
CREATE TABLE usuarios (
    id INT IDENTITY(1,1) PRIMARY KEY,
    usuario VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    rol VARCHAR(20) NOT NULL DEFAULT 'usuario',
    estado BIT NOT NULL DEFAULT 1,
    fecha_creacion DATETIME NOT NULL DEFAULT GETDATE()
);
```

### 2. Configurar el Backend

El backend utiliza Supabase, pero ya está configurado en `main.py`. Si necesitas usar SQL Server directamente, actualiza las conexiones según corresponda.

### 3. Instalar dependencias del Frontend

```bash
cd FRONT/FRONT
npm install
```

### 4. Iniciar el servidor backend

```bash
python main.py
```

El servidor estará disponible en: `http://localhost:8000`

### 5. Iniciar el servidor frontend

```bash
cd FRONT/FRONT
npm run dev
```

El frontend estará disponible en: `http://localhost:5173`

## 📡 API Endpoints

### GET /usuarios
Obtiene la lista de todos los usuarios.

**Response:**
```json
[
  {
    "id": 1,
    "usuario": "admin",
    "email": "admin@ejemplo.com",
    "rol": "admin",
    "estado": 1,
    "fecha_creacion": "2026-01-24T10:30:00"
  }
]
```

### POST /usuarios
Crea un nuevo usuario.

**Body:**
```json
{
  "usuario": "nuevouser",
  "email": "nuevo@ejemplo.com",
  "password": "contraseña123",
  "rol": "usuario",
  "estado": 1
}
```

### GET /usuarios/{id}
Obtiene un usuario específico.

### PUT /usuarios/{id}
Actualiza un usuario existente.

**Body:**
```json
{
  "usuario": "usuariomodificado",
  "email": "modificado@ejemplo.com",
  "password": "nuevacontraseña",
  "rol": "moderador",
  "estado": 1
}
```

> **Nota:** Si no incluyes el campo `password`, la contraseña no será modificada.

### DELETE /usuarios/{id}
Elimina un usuario.

## 🎨 Componente Vue.js

### UsuariosCRUD.vue

El componente implementa todas las operaciones CRUD:

- ✅ **Crear**: Formulario modal para nuevos usuarios
- ✅ **Leer**: Tabla con lista de usuarios
- ✅ **Actualizar**: Editar usuarios existentes
- ✅ **Eliminar**: Eliminar usuarios con confirmación

### Características:

1. **Validación de formularios**: Campos requeridos y verificación de email
2. **Gestión de contraseñas**: Las contraseñas no se muestran en la tabla
3. **Roles**: Admin, Moderador, Usuario
4. **Estado**: Activo/Inactivo con toggle
5. **Mensajes**: Notificaciones de éxito y error
6. **Responsivo**: Diseño adaptable a diferentes pantallas

## 🔐 Seguridad

- Las contraseñas se hashean usando SHA256 en el backend
- Las contraseñas nunca se devuelven en las respuestas de API
- Se valida la unicidad de usuario y email
- Se incluye control de estado (activo/inactivo)

## 📱 Interfaz de Usuario

### Navegación
En la barra superior de la aplicación, verás un botón "Usuarios" que te lleva a la sección de gestión de usuarios.

### Operaciones Principales:

1. **Ver usuarios**: Se muestran en una tabla con todos los detalles
2. **Crear usuario**: Haz clic en "+ Nuevo Usuario"
3. **Editar usuario**: Haz clic en "Editar" en la fila del usuario
4. **Eliminar usuario**: Haz clic en "Eliminar" (requiere confirmación)
5. **Cambiar estado**: Haz clic en el botón de estado (Activo/Inactivo)

## 🔄 Ejemplo de Uso Completo

```javascript
// GET - Obtener todos los usuarios
GET http://localhost:8000/usuarios

// POST - Crear nuevo usuario
POST http://localhost:8000/usuarios
{
  "usuario": "juanperez",
  "email": "juan@ejemplo.com",
  "password": "micontraseña",
  "rol": "usuario",
  "estado": 1
}

// PUT - Actualizar usuario
PUT http://localhost:8000/usuarios/1
{
  "usuario": "juanperez",
  "email": "juan.nuevo@ejemplo.com",
  "rol": "moderador",
  "estado": 1
}

// DELETE - Eliminar usuario
DELETE http://localhost:8000/usuarios/1
```

## 📝 Roles Disponibles

- **admin**: Acceso total al sistema
- **moderador**: Acceso limitado, puede moderar contenido
- **usuario**: Acceso estándar

## 🐛 Solución de Problemas

### El frontend no se conecta al backend
- Verifica que el backend esté corriendo en `http://localhost:8000`
- Revisa que CORS esté habilitado en el backend (ya está configurado)
- Comprueba la consola del navegador para errores

### Error: "Usuario no encontrado"
- Verifica que el ID del usuario sea correcto
- El usuario podría haber sido eliminado

### Error: "Usuario y email deben ser únicos"
- El nombre de usuario o email ya existe en la base de datos
- Usa valores diferentes

## 📞 Soporte

Para reportar problemas o sugerencias, contacta al equipo de desarrollo.

---

**Versión:** 1.0  
**Fecha:** Enero 2026  
**Autor:** Sistema Biblioteca
