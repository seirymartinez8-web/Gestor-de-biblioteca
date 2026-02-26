# 🔄 Guía de Cambio a Producción

Gracias a las mejoras implementadas, cambiar a producción es ahora **mucho más fácil**.

---

## Antes (Sin config.js)
❌ Tenías que editar **6 archivos** diferentes:
- AutoresCRUD.vue
- LibrosCRUD.vue
- EstudiantesCRUD.vue
- PrestamosCRUD.vue
- UsuariosCRUD.vue
- Dashboard.vue

Cada uno con su hardcoding de URL:
```vue
const API_URL = 'http://localhost:8000'
```

**Riesgo**: Olvidar actualizar uno de los archivos → Errores en producción

---

## Ahora (Con config.js)
✅ Solo necesitas editar **1 archivo**:

### Paso 1: Editar `src/config.js`

**Antes (Desarrollo)**:
```javascript
export const API_URL = 'http://localhost:8000'
```

**Después (Producción)**:
```javascript
export const API_URL = 'https://api.tudominio.com'
```

¡Eso es todo! Todos los componentes usarán automáticamente la nueva URL.

---

## 🎯 Ejemplo Práctico

### Escenario 1: Cambiar de localhost a producción
```javascript
// src/config.js

// ❌ Antes (Desarrollo)
export const API_URL = 'http://localhost:8000'

// ✅ Después (Producción con dominio)
export const API_URL = 'https://api.biblioteca.com'
```

### Escenario 2: Cambiar puerto de desarrollo
```javascript
// src/config.js

// ❌ Antes (Puerto por defecto)
export const API_URL = 'http://localhost:8000'

// ✅ Después (Otra máquina en la red)
export const API_URL = 'http://192.168.1.100:8000'
```

### Escenario 3: Usar diferentes URLs según ambiente
```javascript
// src/config.js

// Detectar ambiente automáticamente
const isDevelopment = import.meta.env.DEV
const isProduction = import.meta.env.PROD

export const API_URL = isDevelopment 
  ? 'http://localhost:8000'
  : 'https://api.biblioteca.com'

console.log(`Usando API en: ${API_URL}`)
```

---

## 📋 Checklist de Deployment

### 1. Preparar Frontend
```bash
cd FRONT/FRONT

# Editar config.js
# ↓
# export const API_URL = 'https://tu-api.com'

# Compilar para producción
npm run build

# Resultado: Carpeta 'dist' lista para servir
```

### 2. Preparar Backend
```bash
# Asegurar que requirements.txt está completo
pip freeze > requirements.txt

# Crear archivo .env en servidor con credenciales correctas
# SUPABASE_URL=...
# SUPABASE_KEY=...

# Instalar en servidor
pip install -r requirements.txt

# Usar Gunicorn en producción
pip install gunicorn
gunicorn main:app --workers 4 --bind 0.0.0.0:8000
```

### 3. Servir Frontend en servidor web
```bash
# Copiar contenido de 'dist' a servidor web
# Ejemplo con Nginx:
# ubicación: /var/www/biblioteca

# Configurar NGINX para servir en puerto 80
# y proxy a backend en puerto 8000
```

### 4. Crear DNS / URL
- Registrar dominio: `biblioteca.com`
- Configurar DNS para apuntar al servidor
- Configurar SSL (usar Let's Encrypt)

---

## 🔐 Variables de Entorno por Ambiente

### Desarrollo
```javascript
// src/config.js
export const API_URL = 'http://localhost:8000'

// .env (Python)
SUPABASE_URL=https://mxakpwfnbuzuynlpwclu.supabase.co
SUPABASE_KEY=eyJ...
```

### Producción
```javascript
// src/config.js
export const API_URL = 'https://api.biblioteca.com'

// .env (Python) - EN EL SERVIDOR
SUPABASE_URL=https://mxakpwfnbuzuynlpwclu.supabase.co
SUPABASE_KEY=eyJ...
```

---

## 🚀 Deployment Completo (Ejemplo)

### Opción 1: Usando Vercel (Frontend) + Heroku (Backend)

**Frontend (Vercel)**:
1. Push código a GitHub
2. Conectar repo en Vercel
3. Editar `config.js` para usar `https://api-biblioteca.herokuapp.com`
4. Deploy automático

**Backend (Heroku)**:
1. Push código a GitHub
2. Conectar repo en Heroku
3. Configurar variables de entorno
4. Deploy automático

### Opción 2: VPS Autoadministrado

1. Rentar VPS (Linode, DigitalOcean, etc.)
2. Instalar: Nginx, Python, Node.js
3. Clonar código del repositorio
4. Compilar frontend: `npm run build`
5. Iniciar backend con Gunicorn
6. Configurar Nginx como reverse proxy
7. SSL con Certbot

---

## ✅ Ventajas de Esta Arquitectura

| Aspecto | Antes | Ahora |
|--------|-------|-------|
| **Cambiar URL API** | 6 archivos | 1 archivo |
| **Riesgo de errores** | Alto | Bajo |
| **Mantenibilidad** | Difícil | Fácil |
| **Escalabilidad** | Limitada | Excelente |
| **Testing** | Manual | Automatizable |

---

## 🔧 Tips Adicionales

### Validar Nueva URL Antes de Deploy
```javascript
// src/config.js

export const API_URL = 'https://api.nueva.com'

// En tiempo de desarrollo:
// Verificar configuración
console.error(`⚠️ API apunta a: ${API_URL}`)
```

### Agregar Fallback
```javascript
// src/config.js

export const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

// Entonces puedes usar variable de entorno:
# .env.production
VITE_API_URL=https://api.biblioteca.com
```

---

## 📞 Soporte

Si encuentras problemas:
1. Verifica que `config.js` tiene la URL correcta
2. Revisa que el backend está corriendo
3. Abre DevTools (F12) → Network → ve si las requests van a la URL correcta
4. Verifica CORS en el backend (si es necesario)

---

**Documento actualizado**: Febrero 11, 2026
