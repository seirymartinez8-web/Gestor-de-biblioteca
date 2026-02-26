# 🚀 QUICK START - CRUD Usuarios

## Paso a Paso (5 minutos)

### 1️⃣ Crear la Tabla en SQL Server

Abre SQL Server Management Studio y ejecuta:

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

-- Usuario admin de prueba
-- Contraseña: admin123
INSERT INTO usuarios (usuario, email, password_hash, rol, estado)
VALUES ('admin', 'admin@test.com', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'admin', 1);
```

### 2️⃣ Iniciar Backend

```bash
# Abre PowerShell en la carpeta del proyecto
python main.py

# ✅ Deberías ver:
# INFO:     Uvicorn running on http://127.0.0.1:8000
```

### 3️⃣ Iniciar Frontend

```bash
# Abre otra terminal
cd FRONT/FRONT
npm install  # Solo primera vez
npm run dev

# ✅ Deberías ver:
# VITE v... ready in XXX ms
# ➜  Local:   http://localhost:5173/
```

### 4️⃣ Acceder a la Aplicación

1. Abre tu navegador en: **http://localhost:5173**
2. Haz clic en la pestaña **"Usuarios"** en el menú superior
3. ¡Listo! Puedes comenzar a usar el CRUD

---

## 📋 Operaciones Básicas

### Crear Usuario
1. Haz clic en "+ Nuevo Usuario"
2. Completa los campos:
   - Usuario: `juan` ← Único
   - Email: `juan@ejemplo.com` ← Único
   - Contraseña: `micontraseña` ← Requerido
   - Rol: `usuario` ← Selecciona de lista
   - Estado: ✓ Activo
3. Haz clic en "Guardar"

### Ver Usuarios
- Los usuarios aparecen automáticamente en la tabla
- Muestra: ID, Usuario, Email, Rol, Estado, Fecha Creación

### Editar Usuario
1. En la tabla, busca el usuario
2. Haz clic en "Editar"
3. Modifica los campos necesarios
   - Si cambias contraseña, déjala en blanco para no cambiar
4. Haz clic en "Guardar"

### Cambiar Estado
- Haz clic en el botón "Activo" o "Inactivo" para cambiar el estado
- Se actualiza al instante

### Eliminar Usuario
1. Haz clic en "Eliminar"
2. Confirma en el diálogo
3. Usuario eliminado

---

## 🧪 Pruebas Rápidas (Postman/cURL)

### Ver todos los usuarios
```bash
curl http://localhost:8000/usuarios
```

### Crear usuario
```bash
curl -X POST http://localhost:8000/usuarios \
  -H "Content-Type: application/json" \
  -d '{
    "usuario": "pedro",
    "email": "pedro@ejemplo.com",
    "password": "password123",
    "rol": "usuario",
    "estado": 1
  }'
```

### Ver un usuario
```bash
curl http://localhost:8000/usuarios/1
```

### Actualizar usuario
```bash
curl -X PUT http://localhost:8000/usuarios/1 \
  -H "Content-Type: application/json" \
  -d '{
    "usuario": "pedro",
    "email": "pedro@ejemplo.com",
    "rol": "moderador",
    "estado": 1
  }'
```

### Eliminar usuario
```bash
curl -X DELETE http://localhost:8000/usuarios/1
```

---

## ❌ Solución de Problemas

### "Connection refused" en Frontend
**Problema:** El frontend no puede conectarse al backend
**Solución:**
```bash
# Verifica que el backend esté corriendo en otra terminal
python main.py

# Verifica el puerto 8000 esté disponible
netstat -ano | findstr :8000
```

### "Usuario ya existe"
**Problema:** El nombre de usuario o email ya está en la BD
**Solución:** Usa un usuario/email diferente

### "Supabase client not initialized"
**Problema:** El backend no está conectado a Supabase
**Solución:** 
- Verifica las variables de entorno
- O usa SQL Server directamente (ver CONFIG_SQL_SERVER.md)

### Tabla vacía después de crear usuarios
**Problema:** Los usuarios no aparecen
**Solución:**
- Recarga la página (F5)
- Verifica la consola del navegador para errores (F12)
- Comprueba que el backend esté corriendo

---

## 🎯 Estado Actual

```
✅ Backend: main.py con endpoints CRUD
✅ Frontend: UsuariosCRUD.vue componente completo
✅ Base de Datos: Tabla usuarios en SQL Server
✅ Documentación: Completa y detallada
✅ Integración: App.vue actualizado
```

---

## 📚 Más Información

- Documentación completa: `DOCUMENTACION_USUARIOS.md`
- Resumen técnico: `RESUMEN_IMPLEMENTACION.md`
- SQL Server directo: `CONFIG_SQL_SERVER.md`
- Script SQL: `crear_tabla_usuarios.sql`

---

## 💡 Tips Útiles

1. **Resetear la BD**: Elimina todos los registros
   ```sql
   DELETE FROM usuarios;
   ```

2. **Ver estructura de tabla**:
   ```sql
   EXEC sp_help usuarios;
   ```

3. **Buscar por email**:
   ```sql
   SELECT * FROM usuarios WHERE email = 'usuario@ejemplo.com';
   ```

4. **Cambiar rol de usuario**:
   ```sql
   UPDATE usuarios SET rol = 'admin' WHERE usuario = 'juan';
   ```

---

**¿Listo para empezar? ¡Sigue los pasos 1-4 arriba!**

