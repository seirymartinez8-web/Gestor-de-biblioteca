-- Script para crear todas las tablas en Supabase (PostgreSQL)
-- Ejecuta este script en el SQL Editor de Supabase

-- Tabla de Autores
CREATE TABLE IF NOT EXISTS public.autores (
    id_autor SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    nacionalidad VARCHAR(50)
);

-- Tabla de Libros
CREATE TABLE IF NOT EXISTS public.libros (
    id_libro SERIAL PRIMARY KEY,
    titulo VARCHAR(200) NOT NULL,
    anio_publicacion INTEGER,
    genero VARCHAR(50),
    isbn VARCHAR(20) UNIQUE,
    id_autor INTEGER REFERENCES public.autores(id_autor) ON DELETE SET NULL
);

-- Tabla de Estudiantes
CREATE TABLE IF NOT EXISTS public.estudiantes (
    id_estudiante SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    carrera VARCHAR(100),
    email VARCHAR(100) UNIQUE
);

-- Tabla de Préstamos
CREATE TABLE IF NOT EXISTS public.prestamos (
    id_prestamo SERIAL PRIMARY KEY,
    id_libro INTEGER REFERENCES public.libros(id_libro) ON DELETE CASCADE,
    id_estudiante INTEGER REFERENCES public.estudiantes(id_estudiante) ON DELETE CASCADE,
    fecha_prestamo DATE NOT NULL,
    fecha_devolucion DATE,
    estado VARCHAR(20) DEFAULT 'Activo' CHECK (estado IN ('Activo', 'Devuelto'))
);

-- Tabla de Usuarios (para autenticación)
CREATE TABLE IF NOT EXISTS public.usuarios (
    id SERIAL PRIMARY KEY,
    usuario VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    rol VARCHAR(20) NOT NULL DEFAULT 'usuario' CHECK (rol IN ('admin', 'usuario')),
    estado INTEGER NOT NULL DEFAULT 1,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Índices para mejor rendimiento
CREATE INDEX IF NOT EXISTS idx_libros_autor ON public.libros(id_autor);
CREATE INDEX IF NOT EXISTS idx_libros_isbn ON public.libros(isbn);
CREATE INDEX IF NOT EXISTS idx_prestamos_libro ON public.prestamos(id_libro);
CREATE INDEX IF NOT EXISTS idx_prestamos_estudiante ON public.prestamos(id_estudiante);
CREATE INDEX IF NOT EXISTS idx_prestamos_estado ON public.prestamos(estado);
CREATE INDEX IF NOT EXISTS idx_usuarios_email ON public.usuarios(email);
CREATE INDEX IF NOT EXISTS idx_usuarios_rol ON public.usuarios(rol);

-- Datos de ejemplo para Autores
INSERT INTO public.autores (nombre, nacionalidad) VALUES
    ('Gabriel García Márquez', 'Colombia'),
    ('Isabel Allende', 'Chile'),
    ('Jorge Luis Borges', 'Argentina'),
    ('Octavio Paz', 'México'),
    ('Mario Vargas Llosa', 'Perú')
ON CONFLICT DO NOTHING;

-- Datos de ejemplo para Estudiantes
INSERT INTO public.estudiantes (nombre, carrera, email) VALUES
    ('Ana García', 'Ingeniería de Sistemas', 'ana.garcia@universidad.edu'),
    ('Juan Pérez', 'Medicina', 'juan.perez@universidad.edu'),
    ('María López', 'Derecho', 'maria.lopez@universidad.edu'),
    ('Carlos Rodríguez', 'Arquitectura', 'carlos.rodriguez@universidad.edu')
ON CONFLICT DO NOTHING;

-- Datos de ejemplo para Libros
INSERT INTO public.libros (titulo, anio_publicacion, genero, isbn, id_autor) VALUES
    ('Cien años de soledad', 1967, 'Realismo mágico', '978-0307474728', 1),
    ('El amor en los tiempos del cólera', 1985, 'Romance', '978-0307389732', 1),
    ('La casa de los espíritus', 1982, 'Ficción', '978-0553273915', 2),
    ('El Aleph', 1949, 'Cuentos', '978-0142437889', 3),
    ('La ciudad y los perros', 1963, 'Novela', '978-8420412146', 5)
ON CONFLICT DO NOTHING;

-- Datos de ejemplo para Usuarios (contraseña: admin123 para admin, usuario123 para usuario1)
INSERT INTO public.usuarios (usuario, email, password_hash, rol, estado) VALUES
    ('admin', 'admin@biblioteca.com', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'admin', 1),
    ('usuario1', 'usuario1@biblioteca.com', 'a1d0c6e83f027327d8461063f4ac58a6e3d33edf92f822e146d16ae8ce78b132b', 'usuario', 1)
ON CONFLICT DO NOTHING;

-- Datos de ejemplo para Préstamos
INSERT INTO public.prestamos (id_libro, id_estudiante, fecha_prestamo, fecha_devolucion, estado) VALUES
    (1, 1, '2026-01-15', NULL, 'Activo'),
    (2, 2, '2026-01-20', '2026-02-01', 'Devuelto'),
    (3, 3, '2026-02-01', NULL, 'Activo')
ON CONFLICT DO NOTHING;

-- Habilitar RLS (Row Level Security) - Opcional
-- ALTER TABLE public.autores ENABLE ROW LEVEL SECURITY;
-- ALTER TABLE public.libros ENABLE ROW LEVEL SECURITY;
-- ALTER TABLE public.estudiantes ENABLE ROW LEVEL SECURITY;
-- ALTER TABLE public.prestamos ENABLE ROW LEVEL SECURITY;
-- ALTER TABLE public.usuarios ENABLE ROW LEVEL SECURITY;

-- Políticas de acceso público (para desarrollo) - DESCOMENTA SI ES NECESARIO
-- CREATE POLICY "Enable read access for all users" ON public.autores FOR SELECT USING (true);
-- CREATE POLICY "Enable insert access for all users" ON public.autores FOR INSERT WITH CHECK (true);
-- CREATE POLICY "Enable update access for all users" ON public.autores FOR UPDATE USING (true);
-- CREATE POLICY "Enable delete access for all users" ON public.autores FOR DELETE USING (true);

-- Repite las políticas para las otras tablas...

-- Verificación
SELECT 'Tablas creadas exitosamente. Verifica los datos:' AS mensaje;
SELECT 'Autores: ' || COUNT(*) FROM public.autores;
SELECT 'Libros: ' || COUNT(*) FROM public.libros;
SELECT 'Estudiantes: ' || COUNT(*) FROM public.estudiantes;
SELECT 'Usuarios: ' || COUNT(*) FROM public.usuarios;
SELECT 'Préstamos: ' || COUNT(*) FROM public.prestamos;
