-- Activar Row Level Security en las tablas
ALTER TABLE prestamos ENABLE ROW LEVEL SECURITY;
ALTER TABLE estudiantes ENABLE ROW LEVEL SECURITY;

-- Crear política para que un estudiante solo pueda ver sus propios préstamos
CREATE POLICY "Permitir a estudiantes ver sus préstamos" ON prestamos
FOR SELECT
USING (id_estudiante = auth.uid());

-- Crear política para que solo administradores puedan insertar libros
CREATE POLICY "Solo administradores pueden insertar libros" ON libros
FOR INSERT
USING (auth.role() = 'admin');