-- Script para corregir el auto-incremento en las tablas de Supabase
-- Ejecuta este script en el SQL Editor de Supabase

-- Verificar y corregir la secuencia de autores
DROP SEQUENCE IF EXISTS autores_id_autor_seq CASCADE;
CREATE SEQUENCE autores_id_autor_seq;
ALTER TABLE public.autores 
    ALTER COLUMN id_autor SET DEFAULT nextval('autores_id_autor_seq');
ALTER SEQUENCE autores_id_autor_seq OWNED BY public.autores.id_autor;
SELECT setval('autores_id_autor_seq', COALESCE(MAX(id_autor), 0) + 1, false) FROM public.autores;

-- Verificar y corregir la secuencia de libros
DROP SEQUENCE IF EXISTS libros_id_libro_seq CASCADE;
CREATE SEQUENCE libros_id_libro_seq;
ALTER TABLE public.libros 
    ALTER COLUMN id_libro SET DEFAULT nextval('libros_id_libro_seq');
ALTER SEQUENCE libros_id_libro_seq OWNED BY public.libros.id_libro;
SELECT setval('libros_id_libro_seq', COALESCE(MAX(id_libro), 0) + 1, false) FROM public.libros;

-- Verificar y corregir la secuencia de estudiantes
DROP SEQUENCE IF EXISTS estudiantes_id_estudiante_seq CASCADE;
CREATE SEQUENCE estudiantes_id_estudiante_seq;
ALTER TABLE public.estudiantes 
    ALTER COLUMN id_estudiante SET DEFAULT nextval('estudiantes_id_estudiante_seq');
ALTER SEQUENCE estudiantes_id_estudiante_seq OWNED BY public.estudiantes.id_estudiante;
SELECT setval('estudiantes_id_estudiante_seq', COALESCE(MAX(id_estudiante), 0) + 1, false) FROM public.estudiantes;

-- Verificar y corregir la secuencia de prestamos
DROP SEQUENCE IF EXISTS prestamos_id_prestamo_seq CASCADE;
CREATE SEQUENCE prestamos_id_prestamo_seq;
ALTER TABLE public.prestamos 
    ALTER COLUMN id_prestamo SET DEFAULT nextval('prestamos_id_prestamo_seq');
ALTER SEQUENCE prestamos_id_prestamo_seq OWNED BY public.prestamos.id_prestamo;
SELECT setval('prestamos_id_prestamo_seq', COALESCE(MAX(id_prestamo), 0) + 1, false) FROM public.prestamos;

-- Verificar y corregir la secuencia de usuarios
DROP SEQUENCE IF EXISTS usuarios_id_seq CASCADE;
CREATE SEQUENCE usuarios_id_seq;
ALTER TABLE public.usuarios 
    ALTER COLUMN id SET DEFAULT nextval('usuarios_id_seq');
ALTER SEQUENCE usuarios_id_seq OWNED BY public.usuarios.id;
SELECT setval('usuarios_id_seq', COALESCE(MAX(id), 0) + 1, false) FROM public.usuarios;

-- Verificar la configuración
SELECT 
    table_name,
    column_name,
    column_default
FROM information_schema.columns
WHERE table_schema = 'public'
    AND table_name IN ('autores', 'libros', 'estudiantes', 'prestamos', 'usuarios')
    AND column_name LIKE '%id%'
ORDER BY table_name, ordinal_position;
