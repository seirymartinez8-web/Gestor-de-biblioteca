# Vue 3 + Vite

Este proyecto está configurado para apuntar al backend FastAPI en el puerto 8000.

## Variables de entorno

Asegúrate de que el archivo `.env` contiene la siguiente configuración:

```
VITE_API_URL=http://localhost:8000
VITE_SUPABASE_URL=https://mxakpwfnbuzuynlpwclu.supabase.co
VITE_SUPABASE_KEY=TU_CLAVE_SUPABASE
```

## Iniciar el proyecto

Ejecuta los siguientes comandos:

```bash
npm install
npm run dev
```

El frontend estará disponible en `http://localhost:5173` y se comunicará con el backend en `http://localhost:8000`.
