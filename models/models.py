from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class LoginModel(BaseModel):
    usuario: str = Field(..., description="Nombre de usuario obligatorio")
    password: str = Field(..., min_length=8, description="La contraseña debe tener al menos 8 caracteres")

class ChangePasswordModel(BaseModel):
    user_id: int = Field(..., description="ID del usuario obligatorio")
    password_actual: str = Field(..., min_length=8, description="La contraseña actual debe tener al menos 8 caracteres")
    password_nueva: str = Field(..., min_length=8, description="La nueva contraseña debe tener al menos 8 caracteres")

class AutorModel(BaseModel):
    nombre: str = Field(..., description="El nombre del autor es obligatorio")
    nacionalidad: Optional[str] = None

class LibroModel(BaseModel):
    titulo: str = Field(..., description="El título del libro es obligatorio")
    anio_publicacion: Optional[int] = None
    genero: Optional[str] = None
    isbn: Optional[str] = None
    cantidad: Optional[int] = None
    id_autor: int = Field(..., description="El ID del autor es obligatorio")

class EstudianteModel(BaseModel):
    nombre: str = Field(..., description="El nombre del estudiante es obligatorio")
    carrera: Optional[str] = None
    email: EmailStr = Field(..., description="El email del estudiante es obligatorio y debe ser válido")

class PrestamoModel(BaseModel):
    id_libro: int = Field(..., description="El ID del libro es obligatorio")
    id_estudiante: int = Field(..., description="El ID del estudiante es obligatorio")
    fecha_prestamo: str = Field(..., description="La fecha de préstamo es obligatoria")
    fecha_devolucion: Optional[str] = None
    estado: str = Field(default="Activo", description="El estado del préstamo")

class UsuarioModel(BaseModel):
    usuario: str = Field(..., description="El nombre de usuario es obligatorio")
    email: EmailStr = Field(..., description="El email es obligatorio y debe ser válido")
    password: str = Field(..., min_length=8, description="La contraseña debe tener al menos 8 caracteres")
    rol: str = Field(default="usuario", description="El rol del usuario")
    estado: int = Field(default=1, description="El estado del usuario")