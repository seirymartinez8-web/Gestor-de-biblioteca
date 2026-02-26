-- Script para agregar la columna 'disponible' a la tabla libros
-- Ejecuta este script en el SQL Editor de Supabase

-- Agregar columna disponible (por defecto TRUE = disponible)
ALTER TABLE public.libros 
ADD COLUMN IF NOT EXISTS disponible BOOLEAN DEFAULT TRUE NOT NULL;

-- Actualizar libros existentes para que estén disponibles
UPDATE public.libros 
SET disponible = TRUE 
WHERE disponible IS NULL;

-- Verificar la columna
SELECT column_name, data_type, column_default, is_nullable
FROM information_schema.columns
WHERE table_schema = 'public' 
  AND table_name = 'libros'
  AND column_name = 'disponible';

-- Ver todos los libros con su estado
SELECT id_libro, titulo, disponible 
FROM public.libros;
