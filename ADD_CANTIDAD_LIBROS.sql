-- Script to add the 'cantidad' column to the 'libros' table

ALTER TABLE public.libros
ADD COLUMN cantidad INTEGER DEFAULT 0;

-- Verify the column was added successfully
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_name = 'libros' AND column_name = 'cantidad';