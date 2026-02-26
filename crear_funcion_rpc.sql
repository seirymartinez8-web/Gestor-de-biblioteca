-- Crear función RPC para manejar préstamos de forma atómica
CREATE OR REPLACE FUNCTION procesar_prestamo(
    p_id_libro INT,
    p_id_estudiante INT,
    p_fecha_prestamo DATE,
    p_fecha_devolucion DATE
)
RETURNS VOID AS $$
BEGIN
    -- Verificar disponibilidad del libro
    IF NOT EXISTS (
        SELECT 1
        FROM libros
        WHERE id_libro = p_id_libro AND cantidad > 0
    ) THEN
        RAISE EXCEPTION 'Libro no disponible';
    END IF;

    -- Reducir stock del libro
    UPDATE libros
    SET cantidad = cantidad - 1
    WHERE id_libro = p_id_libro;

    -- Insertar préstamo
    INSERT INTO prestamos (id_libro, id_estudiante, fecha_prestamo, fecha_devolucion, estado)
    VALUES (p_id_libro, p_id_estudiante, p_fecha_prestamo, p_fecha_devolucion, 'Activo');
END;
$$ LANGUAGE plpgsql;