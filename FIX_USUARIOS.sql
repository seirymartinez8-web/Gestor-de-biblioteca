-- ⚡ SCRIPT RÁPIDO: Solo crea la tabla de usuarios
-- Copia este script y ejecútalo en Supabase SQL Editor

-- Crear tabla usuarios
CREATE TABLE IF NOT EXISTS public.usuarios (
    id SERIAL PRIMARY KEY,
    usuario VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    rol VARCHAR(20) NOT NULL DEFAULT 'usuario' CHECK (rol IN ('admin', 'usuario')),
    estado INTEGER NOT NULL DEFAULT 1,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Índices
CREATE INDEX IF NOT EXISTS idx_usuarios_email ON public.usuarios(email);
CREATE INDEX IF NOT EXISTS idx_usuarios_rol ON public.usuarios(rol);

-- Insertar usuarios de prueba
-- admin - contraseña: admin123
-- usuario1 - contraseña: usuario123
INSERT INTO public.usuarios (usuario, email, password_hash, rol, estado) VALUES
    ('admin', 'admin@biblioteca.com', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'admin', 1),
    ('usuario1', 'usuario1@biblioteca.com', 'a1d0c6e83f027327d8461063f4ac58a6e3d33edf92f822e146d16ae8ce78b132b', 'usuario', 1)
ON CONFLICT (usuario) DO NOTHING;

-- Verificar
SELECT 'Tabla usuarios creada. Total de registros:' as mensaje, COUNT(*) as total FROM public.usuarios;
