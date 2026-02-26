-- Script para crear la tabla de usuarios en SQL Server

CREATE TABLE usuarios (
    id INT IDENTITY(1,1) PRIMARY KEY,
    usuario VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    rol VARCHAR(20) NOT NULL DEFAULT 'usuario',
    estado BIT NOT NULL DEFAULT 1,
    fecha_creacion DATETIME NOT NULL DEFAULT GETDATE()
);

-- Crear índices para mejores búsquedas
CREATE INDEX idx_usuario_email ON usuarios(email);
CREATE INDEX idx_usuario_rol ON usuarios(rol);
CREATE INDEX idx_usuario_estado ON usuarios(estado);

-- Insertar un usuario administrador de ejemplo (contraseña: admin123)
-- La contraseña está hasheada con SHA256
INSERT INTO usuarios (usuario, email, password_hash, rol, estado)
VALUES ('admin', 'admin@ejemplo.com', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'admin', 1);

-- Insertar un usuario de ejemplo (contraseña: usuario123)
INSERT INTO usuarios (usuario, email, password_hash, rol, estado)
VALUES ('usuario1', 'usuario1@ejemplo.com', 'a1d0c6e83f027327d8461063f4ac58a6e3d33edf92f822e146d16ae8ce78b132b', 'usuario', 1);
