# Sistema de Roles y Permisos - Configuración

## Descripción Geral
El sistema implementa control de acceso basado en roles (RBAC). Cada usuario tiene un rol que determina qué páginas puede ver y a qué datos puede acceder.

## Roles Configurados

### 1. **ADMIN** 👑
Acceso a **TODAS** las funcionalidades:
- ✅ Dashboard (estadísticas y panel general)
- ✅ Autores (CRUD completo)
- ✅ Libros (CRUD completo)
- ✅ Estudiantes (CRUD completo)
- ✅ Préstamos (gestión completa)
- ✅ Usuarios (gestión de otros usuarios)
- ✅ Cambiar contraseña
- ✅ Cerrar sesión

### 2. **MODERADOR** 📋
Acceso limitado a gestión operativa:
- ❌ Dashboard (NO puede ver)
- ❌ Autores (NO puede ver)
- ✅ Libros (ver, crear, editar, eliminar)
- ✅ Estudiantes (ver, crear, editar, eliminar)
- ✅ Préstamos (ver, crear, editar, eliminar)
- ❌ Usuarios (NO puede ver)
- ✅ Cambiar contraseña
- ✅ Cerrar sesión

## Usuarios de Prueba

### Admin
```
Usuario: admin
Contraseña: password123
Rol: admin
```

### Moderador
```
Usuario: moderador
Contraseña: password123
Rol: moderador
```

### Usuario Regular
```
Usuario: biblioteca_user
Contraseña: password123
Rol: usuario
```

## Cómo Funciona el Sistema

### En el Frontend (Vue 3 Router)

**1. Metadatos de Rutas:**
```javascript
meta: { 
  requiresAuth: true,      // Requiere autenticación
  roles: ['admin']         // Solo admin puede acceder
}
```

**2. Guard de Autorización:**
- Verifica si el usuario está autenticado
- Verifica si el usuario tiene el rol requerido
- Redirige a Dashboard si no tiene permiso

**3. Filtrado del Navbar:**
- Los botones de navegación se muestran/ocultan usando `v-if`
- Función `hasRole(['admin', 'moderador'])` valida permisos
- Muestra el rol del usuario junto a su nombre

### En el Backend (FastAPI)

Pendiente implementar verificación de roles en endpoints. Por ahora, el frontend maneja el control de acceso.

## Archivos Modificados

### Frontend
- `src/router/index.js` - Router con metadatos de roles
- `src/App.vue` - Navbar con filtrado por rol

### Backend
- `main.py` - (Pendiente agregar validación de roles en endpoints)

## Próximos Pasos (Opcional)

1. **Validación en Backend:** Agregar middleware para verificar JWT y roles en cada endpoint
2. **Auditoría:** Registrar acciones de usuarios según su rol
3. **Dashboard Moderador:** Crear dashboard específico para moderadores
4. **Más Roles:** Agregar roles como "usuario_básico", "bibliotecario", etc.

## Pruebas Recomendadas

1. **Login como Admin:**
   - Accede a `http://localhost:5173/login`
   - Login con: `admin` / `password123`
   - Verifica que ves todos los 6 botones (Dashboard, Autores, Libros, Estudiantes, Préstamos, Usuarios)

2. **Login como Moderador:**
   - Logout y login nuevamente
   - Login con: `moderador` / `password123`
   - Verifica que ves solo 3 botones (Libros, Estudiantes, Préstamos)
   - Intenta acceder manualmente a `/dashboard` - debe redirigir

3. **Cambiar Contraseña:**
   - Ambos roles pueden cambiar su contraseña
   - El botón "Cambiar contraseña" visible para todos

## Seguridad

⚠️ **Nota Importante:** 
- El frontend controla la visibilidad de UI (UX)
- Para seguridad real, valida roles en el backend también
- Nunca confíes solo en validación frontend

## Configurar Más Roles (Futuro)

Para agregar un nuevo rol (ej: "bibliotecario"):

1. En `router/index.js`:
```javascript
meta: { roles: ['admin', 'bibliotecario'] }
```

2. En `App.vue`:
```javascript
v-if="hasRole(['admin', 'bibliotecario'])"
```

3. Crear usuario en Supabase con rol: "bibliotecario"
