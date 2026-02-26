from fastapi import APIRouter
from models.models import LoginModel, ChangePasswordModel, AutorModel, LibroModel, EstudianteModel, PrestamoModel, UsuarioModel

router = APIRouter()

# Ejemplo de ruta
@router.post("/login")
def login(data: LoginModel):
    return {"message": "Login exitoso"}