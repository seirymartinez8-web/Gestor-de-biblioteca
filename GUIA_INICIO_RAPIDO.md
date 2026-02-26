# 🚀 Guía de Inicio Rápido - Ejecución del Proyecto

## Requisitos Previos
- ✅ Python 3.9+
- ✅ Node.js 14+
- ✅ Archivo `.env` en la raíz del proyecto con credenciales de Supabase

---

## 1️⃣ Iniciar el Backend (FastAPI)

### Opción A: PowerShell
```powershell
cd c:\Users\Sarahi\Documents\proyecto
venv\Scripts\Activate.ps1
python main.py
```

**Esperado**: 
```
INFO: Application startup complete.
INFO: Uvicorn running on http://127.0.0.1:8000
```

### Opción B: Terminal alternativa
```bash
python venv/Scripts/activate
python main.py
```

---

## 2️⃣ Iniciar el Frontend (Vue.js + Vite)

### En otra ventana de terminal:
```bash
cd c:\Users\Sarahi\Documents\proyecto\FRONT\FRONT
npm run dev
```

**Esperado**:
```
➜  Local:   http://localhost:5174/
```

---

## 3️⃣ Acceder a la Aplicación

1. Abre tu navegador
2. Ve a: `http://localhost:5174`
3. ¡Listo! La aplicación debería cargar correctamente

---

## 🔍 Verificar que todo funciona

### Test del Backend
```powershell
Invoke-WebRequest -Uri "http://localhost:8000/libros" -UseBasicParsing
# Debe retornar Status 200
```

### Test del Frontend
- Abre `http://localhost:5174`
- Verifica que el Dashboard muestre estadísticas
- Ve a la pestaña "Libros" y confirma que se cargan los datos

---

## 🛑 Solución de Problemas

### Puerto 8000 ya está en uso
```powershell
# Matar proceso en puerto 8000
netstat -ano | findstr :8000
taskkill /PID [PID] /F
# Luego reinicia el servidor
```

### Puerto 5174 ya está en uso
```bash
# Vite automáticamente prueba con el siguiente puerto (5175)
# O puedes especificar un puerto:
npm run dev -- --port 3000
```

### Error: "SUPABASE_KEY not found"
- Verifica que el archivo `.env` exista en la raíz del proyecto
- Asegúrate de que contiene: `SUPABASE_KEY=...`
- Las credenciales deben ser correctas

### Frontend no se conecta al backend
- Verifica que el backend está corriendo en puerto 8000
- En Chrome DevTools (F12), ve a Console y busca errores
- Revisa si CORS está habilitado en FastAPI

---

## 📚 Estructura de Directorios

```
proyecto/
├── main.py                 # Backend FastAPI
├── requirements.txt        # Dependencias Python
├── .env                   # Variables de entorno
├── venv/                  # Virtual environment Python
│
└── FRONT/FRONT/           # Aplicación Vue.js
    ├── src/
    │   ├── App.vue        # Componente principal
    │   ├── main.js        # Punto de entrada
    │   ├── config.js      # ⭐ Configuración centralizada
    │   ├── style.css      # Estilos globales
    │   └── components/    # Componentes Vue
    │       ├── Dashboard.vue
    │       ├── AutoresCRUD.vue
    │       ├── LibrosCRUD.vue
    │       ├── EstudiantesCRUD.vue
    │       ├── PrestamosCRUD.vue
    │       └── UsuariosCRUD.vue
    │
    ├── package.json       # Dependencias Node.js
    ├── vite.config.js     # Configuración Vite
    └── index.html         # HTML principal
```

---

## ⚙️ Variables de Entorno (.env)

Ubicación: `c:\Users\Sarahi\Documents\proyecto\.env`

```env
SUPABASE_URL=https://mxakpwfnbuzuynlpwclu.supabase.co
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Importante**: ¡Nunca commits este archivo a Git! Usa `.gitignore`

---

## 🎯 Próximos Comandos Útiles

### Instalar/Actualizar dependencias Python
```bash
pip install -r requirements.txt
```

### Instalar/Actualizar dependencias Node.js
```bash
cd FRONT/FRONT
npm install
```

### Compilar Frontend para Producción
```bash
npm run build
# Genera carpeta: FRONT/FRONT/dist/
```

---

## 📞 Soporte

Si encuentras problemas:
1. Revisa la consola de la aplicación (F12 en el navegador)
2. Verifica los logs del backend (terminal donde corre Python)
3. Asegúrate de que los puertos 8000 y 5174 están disponibles
4. Revisa que la conexión a Supabase sea válida

---

**Última actualización**: Febrero 11, 2026
