# 🚀 Guía de Despliegue y Configuración Final

## ✅ Verificación Previa

Antes de iniciar, verifica que tienes:

```bash
✅ Python 3.8+       → python --version
✅ Node.js 16+       → node --version
✅ npm 7+            → npm --version
✅ SQL Server        → (Instalado y corriendo)
```

---

## 1️⃣ Configuración de Base de Datos

### Opción A: SQL Server (Recomendado)

```sql
-- Abre SQL Server Management Studio
-- 1. Crea una nueva base de datos
CREATE DATABASE biblioteca;

-- 2. Ejecuta el script
-- Abre el archivo: crear_tabla_usuarios.sql
-- O ejecuta manualmente:

USE biblioteca;

CREATE TABLE usuarios (
    id INT IDENTITY(1,1) PRIMARY KEY,
    usuario VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    rol VARCHAR(20) NOT NULL DEFAULT 'usuario',
    estado BIT NOT NULL DEFAULT 1,
    fecha_creacion DATETIME NOT NULL DEFAULT GETDATE()
);

-- Índices
CREATE INDEX idx_usuario_email ON usuarios(email);
CREATE INDEX idx_usuario_rol ON usuarios(rol);
CREATE INDEX idx_usuario_estado ON usuarios(estado);

-- Datos de prueba
INSERT INTO usuarios (usuario, email, password_hash, rol, estado)
VALUES 
    ('admin', 'admin@test.com', '03ac674216f3e15c761ee1a5e255f067953623c8b388b4459e13f978d7c846f4', 'admin', 1),
    ('moderador', 'moderador@test.com', '03ac674216f3e15c761ee1a5e255f067953623c8b388b4459e13f978d7c846f4', 'moderador', 1);
```

### Opción B: Supabase (Actual)

La configuración de Supabase ya está en `main.py`:
- URL: https://bdbzrgmufozzltzqeqel.supabase.co
- Configura la variable de entorno `SUPABASE_KEY`

---

## 2️⃣ Configuración del Backend

### Paso 1: Preparar el entorno

```bash
# Ir a la carpeta del proyecto
cd c:\Users\Sarahi\Documents\proyecto

# Crear entorno virtual (si no existe)
python -m venv venv

# Activar entorno virtual
venv\Scripts\activate

# En PowerShell si da error:
# Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Paso 2: Instalar dependencias

```bash
# Actualizar pip
python -m pip install --upgrade pip

# Instalar requisitos
pip install -r requirements.txt

# Si falta algún paquete:
pip install fastapi uvicorn supabase pydantic
```

### Paso 3: Configurar variables de entorno (Opcional)

Crea un archivo `.env` en la raíz:

```env
# Supabase
SUPABASE_URL=https://bdbzrgmufozzltzqeqel.supabase.co
SUPABASE_KEY=tu_clave_aqui

# O SQL Server
DATABASE_SERVER=localhost
DATABASE_NAME=biblioteca
DATABASE_USER=sa
DATABASE_PASSWORD=tu_contraseña
DATABASE_PORT=1433
```

### Paso 4: Iniciar el servidor

```bash
# Asegúrate de estar en la carpeta del proyecto
# y que el venv esté activado

python main.py

# Deberías ver:
# INFO:     Uvicorn running on http://127.0.0.1:8000
# INFO:     Application startup complete
```

**✅ Backend listo en:** http://localhost:8000

---

## 3️⃣ Configuración del Frontend

### Paso 1: Ir a la carpeta del frontend

```bash
# Abre OTRA terminal
cd c:\Users\Sarahi\Documents\proyecto\FRONT\FRONT
```

### Paso 2: Instalar dependencias

```bash
# Primera vez solamente
npm install

# Si hay problemas:
npm install --legacy-peer-deps
```

### Paso 3: Iniciar el servidor de desarrollo

```bash
# Inicia el servidor Vite
npm run dev

# Deberías ver:
# ➜  Local:   http://localhost:5173/
# ➜  Press q to quit
```

**✅ Frontend listo en:** http://localhost:5173

---

## 4️⃣ Acceso a la Aplicación

### En tu navegador:

1. Abre: **http://localhost:5173**
2. Haz clic en pestaña: **"Usuarios"**
3. ¡Listo para usar!

### Usuarios de prueba:

```
Credenciales de ejemplo (NO son login, solo para tabla):

Usuario 1:
- Usuario: admin
- Email: admin@test.com
- Rol: admin

Usuario 2:
- Usuario: usuario1
- Email: usuario1@test.com
- Rol: usuario
```

---

## 5️⃣ Pruebas del Sistema

### Test 1: Ver usuarios
```bash
curl http://localhost:8000/usuarios
```

### Test 2: Crear usuario
```bash
curl -X POST http://localhost:8000/usuarios \
  -H "Content-Type: application/json" \
  -d '{
    "usuario": "prueba",
    "email": "prueba@test.com",
    "password": "test123",
    "rol": "usuario",
    "estado": 1
  }'
```

### Test 3: Actualizar usuario
```bash
curl -X PUT http://localhost:8000/usuarios/1 \
  -H "Content-Type: application/json" \
  -d '{
    "usuario": "admin",
    "email": "admin@test.com",
    "rol": "admin",
    "estado": 1
  }'
```

### Test 4: Eliminar usuario
```bash
curl -X DELETE http://localhost:8000/usuarios/3
```

---

## 6️⃣ Estructura de Carpetas

```
proyecto/
├── main.py                          ← Backend FastAPI
├── requirements.txt                 ← Dependencias Python
├── crear_tabla_usuarios.sql         ← Script SQL
│
├── FRONT/FRONT/                     ← Frontend Vue.js
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── App.vue                  ← App Principal
│       ├── main.js
│       ├── style.css
│       └── components/
│           ├── AutoresCRUD.vue
│           ├── LibrosCRUD.vue
│           ├── EstudiantesCRUD.vue
│           ├── PrestamosCRUD.vue
│           └── UsuariosCRUD.vue     ← NUEVO
│
├── Documentación/
│   ├── README_USUARIOS.md           ← Resumen final
│   ├── QUICK_START.md               ← Inicio rápido
│   ├── DOCUMENTACION_USUARIOS.md    ← Manual completo
│   ├── ARQUITECTURA.md              ← Diagramas
│   ├── CONFIG_SQL_SERVER.md         ← Alternativa SQL
│   ├── FUNCIONALIDADES_EXTRAS.md    ← Mejoras
│   └── RESUMEN_IMPLEMENTACION.md    ← Técnico
│
└── venv/                            ← Entorno virtual Python
```

---

## 7️⃣ Comandos Útiles

### Backend

```bash
# Iniciar servidor
python main.py

# Ver documentación API (Swagger)
# Abre en navegador: http://localhost:8000/docs

# Ver esquema OpenAPI
# Abre en navegador: http://localhost:8000/openapi.json

# Detener servidor
# Presiona: Ctrl + C
```

### Frontend

```bash
# Instalar dependencias
npm install

# Iniciar en desarrollo
npm run dev

# Build para producción
npm run build

# Vista previa de producción
npm run preview

# Detener servidor
# Presiona: Ctrl + C
```

### Base de Datos

```bash
# Ver usuarios en SQL Server
SELECT * FROM usuarios;

# Contar usuarios
SELECT COUNT(*) FROM usuarios;

# Ver usuarios activos
SELECT * FROM usuarios WHERE estado = 1;

# Ver por rol
SELECT * FROM usuarios WHERE rol = 'admin';

# Resetear tabla
DELETE FROM usuarios;
```

---

## 🔧 Solución de Problemas

### "ModuleNotFoundError: No module named 'fastapi'"

```bash
# Solución: Instala las dependencias
pip install -r requirements.txt
```

### "Port 8000 already in use"

```bash
# Solución 1: Mata el proceso
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Solución 2: Usa otro puerto
# En main.py, cambia: uvicorn.run(app, host="127.0.0.1", port=8001)
```

### "Port 5173 already in use"

```bash
# Solución: Usa otro puerto
npm run dev -- --port 5174
```

### "Cannot GET /"

```bash
# Solución: El frontend no está corriendo
# Asegúrate de ejecutar: npm run dev
# En la terminal correcta
```

### "API Error: Connection refused"

```bash
# Solución: El backend no está corriendo
# Asegúrate de ejecutar: python main.py
# En otra terminal
```

### "Error: Cannot find module 'vue'"

```bash
# Solución: Instala dependencias frontend
cd FRONT/FRONT
npm install
```

### "Supabase client not initialized"

```bash
# Solución: Configura la variable SUPABASE_KEY
# O usa SQL Server (ver CONFIG_SQL_SERVER.md)
```

---

## 📋 Checklist de Configuración

- [ ] Python 3.8+ instalado
- [ ] Node.js 16+ instalado
- [ ] SQL Server instalado y corriendo
- [ ] Base de datos "biblioteca" creada
- [ ] Tabla "usuarios" creada
- [ ] Venv Python creado y activado
- [ ] Dependencias Python instaladas
- [ ] Dependencias Node instaladas
- [ ] Backend corriendo en puerto 8000
- [ ] Frontend corriendo en puerto 5173
- [ ] Puedo acceder a http://localhost:5173
- [ ] Pestaña "Usuarios" visible
- [ ] Puedo crear un usuario
- [ ] Puedo editar un usuario
- [ ] Puedo eliminar un usuario

---

## 🎯 Configuración de Desarrollo (VSCode)

### Extensiones recomendadas

```
- Vetur (o Volar para Vue 3)
- Python
- Pylance
- Thunder Client (para probar APIs)
- SQL Server (mssql)
```

### Settings recomendados (.vscode/settings.json)

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/venv/bin/python",
  "python.linting.enabled": true,
  "python.formatting.provider": "black",
  "[python]": {
    "editor.defaultFormatter": "ms-python.python",
    "editor.formatOnSave": true
  },
  "[vue]": {
    "editor.defaultFormatter": "esbenp.prettier-vscode",
    "editor.formatOnSave": true
  }
}
```

---

## 🚢 Preparación para Producción

### Backend

```python
# En main.py, cambiar:
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host="0.0.0.0",  # Accesible desde fuera
        port=8000,
        log_level="info"
    )
```

### Frontend

```bash
# Build para producción
npm run build

# Esto genera carpeta 'dist' con archivos optimizados
# Deploy los archivos de 'dist' en un servidor web
```

### Seguridad

```bash
# Cambiar claves de seguridad
# En main.py, usar JWT tokens
# En variables de entorno, usar valores reales
# Habilitar HTTPS en producción
```

---

## 📞 Soporte

Si tienes problemas:

1. Revisa el archivo **DOCUMENTACION_USUARIOS.md**
2. Consulta **ARQUITECTURA.md** para entender el flujo
3. Lee las secciones de "Solución de Problemas"
4. Verifica los logs en la terminal

---

## 🎉 ¡LISTO!

Una vez completados estos pasos:

```
✅ Backend corriendo
✅ Frontend corriendo
✅ Base de datos configurada
✅ CRUD usuarios funcional
✅ Documentación disponible
```

**¡Ahora puedes comenzar a usar el sistema!**

---

**Fecha:** Enero 2026  
**Versión:** 1.0  
**Estado:** Listo para producción
