# 🏗️ Arquitectura del Sistema - CRUD Usuarios

## Diagrama General

```
┌─────────────────────────────────────────────────────────────────┐
│                    NAVEGADOR (Cliente)                          │
│                  http://localhost:5173                          │
│                                                                 │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │             Vue.js Frontend (FRONT/FRONT/)                │ │
│  │                                                           │ │
│  │  ┌────────────────────────────────────────────────────┐  │ │
│  │  │           App.vue (Contenedor Principal)           │  │ │
│  │  │                                                    │  │ │
│  │  │  Navbar con pestañas:                             │  │ │
│  │  │  - Autores                                        │  │ │
│  │  │  - Libros                                         │  │ │
│  │  │  - Estudiantes                                    │  │ │
│  │  │  - Préstamos                                      │  │ │
│  │  │  - [👤 Usuarios] ← NUEVO                         │  │ │
│  │  │                                                    │  │ │
│  │  │  ┌──────────────────────────────────────────┐    │  │ │
│  │  │  │    UsuariosCRUD.vue Componente           │    │  │ │
│  │  │  │                                          │    │  │ │
│  │  │  │  - Tabla de Usuarios                     │    │  │ │
│  │  │  │  - Modal Crear/Editar                    │    │  │ │
│  │  │  │  - Validaciones                          │    │  │ │
│  │  │  │  - Mensajes de Feedback                  │    │  │ │
│  │  │  └──────────────────────────────────────────┘    │  │ │
│  │  └────────────────────────────────────────────────────┘  │ │
│  │                                                           │ │
│  │  Librerías:                                             │ │
│  │  - Vue 3 (Framework)                                    │ │
│  │  - Axios (HTTP Client)                                 │ │
│  │  - Vite (Build Tool)                                   │ │
│  │                                                           │ │
│  └───────────────────────────────────────────────────────────┘ │
│                                ↓                                │
│                         HTTP Requests                          │
│                                ↓                                │
└─────────────────────────────────────────────────────────────────┘
         │
         │  JSON over HTTP
         │  GET, POST, PUT, DELETE
         │
         ↓
┌─────────────────────────────────────────────────────────────────┐
│                    FastAPI Backend                              │
│                  http://localhost:8000                          │
│                                                                 │
│  main.py                                                        │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │              Endpoints CRUD Usuarios                     │  │
│  │                                                         │  │
│  │  GET    /usuarios              → Obtener todos         │  │
│  │  POST   /usuarios              → Crear nuevo           │  │
│  │  GET    /usuarios/{id}         → Obtener uno           │  │
│  │  PUT    /usuarios/{id}         → Actualizar            │  │
│  │  DELETE /usuarios/{id}         → Eliminar              │  │
│  │                                                         │  │
│  └─────────────────────────────────────────────────────────┘  │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │           Modelos Pydantic (Validación)                 │  │
│  │                                                         │  │
│  │  class UsuarioModel:                                    │  │
│  │    - usuario: str                                       │  │
│  │    - email: str                                         │  │
│  │    - password: str (opcional)                           │  │
│  │    - rol: str                                           │  │
│  │    - estado: int                                        │  │
│  │                                                         │  │
│  └─────────────────────────────────────────────────────────┘  │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │         Funciones de Seguridad                          │  │
│  │                                                         │  │
│  │  - hash_password() → SHA256                             │  │
│  │  - Validación de unicidad (usuario, email)             │  │
│  │  - CORS habilitado                                      │  │
│  │                                                         │  │
│  └─────────────────────────────────────────────────────────┘  │
│                                                                 │
│  Librerías:                                                     │
│  - FastAPI (Framework)                                         │
│  - Pydantic (Validación)                                       │
│  - Supabase (ORM/BD)                                           │
│  - CORS Middleware                                             │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
         │
         │  Supabase Client
         │  PostgreSQL/SQL Queries
         │
         ↓
┌─────────────────────────────────────────────────────────────────┐
│                  Base de Datos                                  │
│          (Supabase o SQL Server)                               │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │              Tabla: usuarios                            │  │
│  │                                                         │  │
│  │  Columnas:                                              │  │
│  │  ├── id (INT, PK, AI)                                   │  │
│  │  ├── usuario (VARCHAR 50, UNIQUE)                       │  │
│  │  ├── email (VARCHAR 100, UNIQUE)                        │  │
│  │  ├── password_hash (VARCHAR 255)                        │  │
│  │  ├── rol (VARCHAR 20, DEFAULT 'usuario')                │  │
│  │  ├── estado (BIT, DEFAULT 1)                            │  │
│  │  └── fecha_creacion (DATETIME, DEFAULT GETDATE())       │  │
│  │                                                         │  │
│  │  Índices:                                               │  │
│  │  - idx_usuario_email                                    │  │
│  │  - idx_usuario_rol                                      │  │
│  │  - idx_usuario_estado                                   │  │
│  │                                                         │  │
│  └─────────────────────────────────────────────────────────┘  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## Flujo de Datos - Crear Usuario

```
Usuario Frontend             API Backend              Base de Datos
    │                            │                         │
    │ 1. Completa Formulario      │                         │
    ├─────────────────────────┐   │                         │
    │                         │   │                         │
    │ 2. Valida (frontend)◄───┘   │                         │
    │                             │                         │
    │ 3. POST /usuarios           │                         │
    │    + Datos                  │                         │
    ├────────────────────────────→│                         │
    │                             │ 4. Valida Pydantic     │
    │                             ├────────────────────┐   │
    │                             │                    │   │
    │                             │ 5. Hash Password   │   │
    │                             │ 6. Insert DB       │   │
    │                             ├───────────────────────→│
    │                             │                        │
    │                             │ 7. Guarda registro    │
    │                             │ 8. Retorna ID         │
    │                             │◄───────────────────────┤
    │                             │                         │
    │ 9. Respuesta 200 OK         │                         │
    │ + Datos Usuario             │                         │
    │◄────────────────────────────┤                         │
    │                             │                         │
    │ 10. Actualiza Tabla         │                         │
    │ 11. Muestra Mensaje         │                         │
    │     de Éxito                │                         │
    │                             │                         │
```

## Arquitectura de Capas

```
┌────────────────────────────────────────────────────────────┐
│                    PRESENTACIÓN                            │
│  (Vue.js - Interfaz de Usuario)                           │
│  ├── UsuariosCRUD.vue                                     │
│  ├── Tabla de datos                                       │
│  ├── Modal de formulario                                  │
│  └── Mensajes de feedback                                 │
└────────────────────────────────────────────────────────────┘
         ↓                    ↑
    Axios HTTP          JSON Response
         ↓                    ↑
┌────────────────────────────────────────────────────────────┐
│                    API REST (FastAPI)                      │
│  (Lógica de Negocio)                                       │
│  ├── @app.get("/usuarios")                                │
│  ├── @app.post("/usuarios")                               │
│  ├── @app.put("/usuarios/{id}")                           │
│  ├── @app.delete("/usuarios/{id}")                        │
│  ├── Validación de datos                                  │
│  └── Gestión de errores                                   │
└────────────────────────────────────────────────────────────┘
         ↓                    ↑
  SQL Queries          Row Results
         ↓                    ↑
┌────────────────────────────────────────────────────────────┐
│                PERSISTENCIA DE DATOS                       │
│  (Base de Datos)                                           │
│  ├── Tabla usuarios                                        │
│  ├── Índices                                               │
│  ├── Restricciones (UNIQUE, NOT NULL)                     │
│  └── Triggers (DEFAULT, GETDATE())                        │
└────────────────────────────────────────────────────────────┘
```

## Ciclo de Vida - Componente UsuariosCRUD.vue

```
┌─────────────────────────────────────┐
│  1. Montaje (onMounted)             │
│     └─→ Cargar usuarios (GET)       │
└──────────────┬──────────────────────┘
               │
       ┌───────┴────────┬──────────────┬──────────────┐
       │                │              │              │
       ↓                ↓              ↓              ↓
┌──────────────┐  ┌──────────────┐ ┌─────────┐  ┌──────────────┐
│ Ver Usuarios │  │ Crear        │ │ Editar  │  │ Eliminar     │
│ (GET)        │  │ (POST)       │ │ (PUT)   │  │ (DELETE)     │
└──────────────┘  └──────────────┘ └─────────┘  └──────────────┘
      │                │              │              │
      │                │              │              │
      └────────────────┴──────────────┴──────────────┘
                       │
              ┌────────┴────────┐
              │                 │
              ↓                 ↓
      ┌─────────────────┐  ┌─────────────┐
      │ Mensaje Éxito   │  │ Mensaje     │
      │ (verde)         │  │ Error (rojo)│
      └─────────────────┘  └─────────────┘
              │                 │
              │                 │
              └────────┬────────┘
                       │
              ┌────────┴────────┐
              │ Auto-desaparición
              │ (3 segundos)
              └─────────────────┘
```

## Tabla: Relaciones de Módulos

| Módulo | Depende de | Usado por | Responsabilidad |
|--------|-----------|-----------|-----------------|
| App.vue | UsuariosCRUD.vue | - | Contenedor principal |
| UsuariosCRUD.vue | Axios, API | App.vue | UI del CRUD |
| main.py (API) | Supabase, Pydantic | Frontend | Lógica negocio |
| Supabase Client | BD | main.py | Persistencia |
| Tabla usuarios | - | Supabase | Almacenamiento |

## Seguridad - Capas de Validación

```
┌──────────────────────────────────────────────────┐
│  FRONTEND (UsuariosCRUD.vue)                     │
│  - Validación de campos requeridos               │
│  - Formato de email (básico)                     │
│  - Confirmación antes de eliminar                │
└──────────────────────────────────────────────────┘
         ↓
┌──────────────────────────────────────────────────┐
│  API (main.py)                                   │
│  - Validación Pydantic                           │
│  - Hash de contraseñas (SHA256)                  │
│  - Manejo de excepciones                         │
│  - CORS habilitado                               │
└──────────────────────────────────────────────────┘
         ↓
┌──────────────────────────────────────────────────┐
│  BASE DE DATOS                                   │
│  - Restricción UNIQUE (usuario, email)           │
│  - Restricción NOT NULL                          │
│  - Índices para búsquedas rápidas                │
│  - Datos hasheados                               │
└──────────────────────────────────────────────────┘
```

## Requisitos No Funcionales

| Requisito | Implementación | Estado |
|-----------|---------------|--------|
| Rendimiento | Índices en BD | ✅ |
| Escalabilidad | API REST stateless | ✅ |
| Seguridad | Hash SHA256, CORS | ✅ |
| Usabilidad | UI intuitiva | ✅ |
| Mantenibilidad | Código modular | ✅ |
| Documentación | Guías completas | ✅ |

---

**Esta arquitectura permite que el sistema sea escalable, mantenible y seguro.**
