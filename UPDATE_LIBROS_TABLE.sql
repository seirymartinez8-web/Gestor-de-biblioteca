-- Script para agregar la columna 'cantidad' a la tabla libros
-- y eliminar la columna 'disponible' si existe.
-- Ejecuta este script en el SQL Editor de Supabase.

-- 1. Agregar columna 'cantidad' para gestionar el stock de libros.
-- Por defecto, asumimos que hay 1 copia de cada libro existente.
ALTER TABLE public.libros 
ADD COLUMN IF NOT EXISTS cantidad INTEGER DEFAULT 1 NOT NULL;

-- 2. (Opcional) Si la columna 'disponible' ya no se usará, se puede eliminar.
-- ALTER TABLE public.libros
-- DROP COLUMN IF EXISTS disponible;

-- Verificar los cambios
SELECT id_libro, titulo, cantidad
FROM public.libros;