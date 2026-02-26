// Configuración centralizada de la API
export const API_URL = 'http://localhost:8000'; // Actualizado para apuntar al backend FastAPI

// Endpoints disponibles
export const endpoints = {
  login: `${API_URL}/login`,
  autores: `${API_URL}/autores`,
  libros: `${API_URL}/libros`,
  estudiantes: `${API_URL}/estudiantes`,
  prestamos: `${API_URL}/prestamos`,
  usuarios: `${API_URL}/usuarios`,
  reportes: `${API_URL}/reportes`
}

// Configuración de Supabase (si se necesita en el frontend)
export const supabaseConfig = {
  url: import.meta.env.VITE_SUPABASE_URL,
  anonKey: import.meta.env.VITE_SUPABASE_ANON_KEY
}
