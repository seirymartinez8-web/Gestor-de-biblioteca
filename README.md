# Proyecto Integrado

## Backend

El backend está implementado con FastAPI y está configurado para ejecutarse en el puerto 8000.

## Frontend

El frontend utiliza Vue 3 + Vite y está configurado para comunicarse con el backend en el puerto 8000.

## Configuración

1. Asegúrate de que el backend esté corriendo en `http://localhost:8000`.
2. Configura las variables de entorno en el archivo `.env` del frontend:

```
VITE_API_URL=http://localhost:8000
VITE_SUPABASE_URL=https://mxakpwfnbuzuynlpwclu.supabase.co
VITE_SUPABASE_KEY=TU_CLAVE_SUPABASE
```

3. Inicia el frontend con:

```bash
npm install
npm run dev
```

El frontend estará disponible en `http://localhost:5173`.