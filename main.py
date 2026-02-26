import os
from contextlib import asynccontextmanager
from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse, JSONResponse
import csv
import io
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, Field
from supabase import create_client, Client
import hashlib
from dotenv import load_dotenv
import jwt
from datetime import datetime, timedelta, timezone
from bcrypt import hashpw, gensalt, checkpw
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from models.models import LoginModel, ChangePasswordModel, AutorModel, LibroModel, EstudianteModel, PrestamoModel, UsuarioModel

# Cargar variables de entorno desde .env
load_dotenv()

# Validar que las variables de entorno necesarias estén definidas
SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise RuntimeError("SUPABASE_URL y SUPABASE_KEY deben estar definidas en las variables de entorno.")

# JWT Configuration
SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "tu_secreto_super_seguro_cambiar_en_produccion")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 24 horas

# Initialize client globally but set it up in startup event or lazily
supabase: Optional[Client] = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load environment variables on startup
    # Note: Hardcoding for testing. In production, use os.environ.get("SUPABASE_URL")
    url: str = "https://mxakpwfnbuzuynlpwclu.supabase.co"
    key: str = os.environ.get("SUPABASE_KEY")

    if not url or not key:
        print("WARNING: SUPABASE_URL and/or SUPABASE_KEY not found in environment variables.")
        print("Please set them before using database endpoints.")
    else:
        global supabase
        try:
            supabase = create_client(url, key)
            print("Supabase client initialized.")
        except Exception as e:
            print(f"Failed to initialize Supabase client: {e}")
    
    yield
    # Cleanup if necessary

app = FastAPI(lifespan=lifespan)

# CORS middleware - Permitir acceso desde frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174"],  # Permitir solicitudes desde el origen correcto
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

security = HTTPBearer()

def verify_token(credentials: HTTPAuthorizationCredentials):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expirado")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Token inválido")

@app.get("/")
def read_root():
    return {"message": "Hello World. Supabase API is running."}

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

@app.post("/login")
def login(login: LoginModel):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    try:
        # Buscar usuario en la base de datos
        response = supabase.table("usuarios").select("id, usuario, email, password_hash, rol").eq("usuario", login.usuario).execute()

        if not response.data:
            raise HTTPException(status_code=401, detail="Usuario o contraseña incorrectos")

        usuario_db = response.data[0]

        # Verificar contraseña usando bcrypt
        if not checkpw(login.password.encode('utf-8'), usuario_db.get("password_hash").encode('utf-8')):
            raise HTTPException(status_code=401, detail="Usuario o contraseña incorrectos")

        # Crear token JWT
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={
                "sub": usuario_db.get("usuario"),
                "id": usuario_db.get("id"),
                "email": usuario_db.get("email"),
                "rol": usuario_db.get("rol")
            },
            expires_delta=access_token_expires
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
            "usuario": {
                "id": usuario_db.get("id"),
                "usuario": usuario_db.get("usuario"),
                "email": usuario_db.get("email"),
                "rol": usuario_db.get("rol")
            }
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/change-password")
def change_password(change_password: ChangePasswordModel):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    try:
        # Obtener el usuario actual
        response = supabase.table("usuarios").select("id, usuario, password_hash").eq("id", change_password.id).execute()
        
        if not response.data:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        
        usuario_db = response.data[0]
        password_actual_hash = hash_password(change_password.password_actual)
        
        # Verificar que la contraseña actual es correcta
        if usuario_db.get("password_hash") != password_actual_hash:
            raise HTTPException(status_code=401, detail="La contraseña actual es incorrecta")
        
        # Verificar que la nueva contraseña no es igual a la anterior
        if change_password.password_actual == change_password.password_nueva:
            raise HTTPException(status_code=400, detail="La nueva contraseña debe ser diferente a la actual")
        
        # Actualizar la contraseña
        new_password_hash = hash_password(change_password.password_nueva)
        response = supabase.table("usuarios").update({
            "password_hash": new_password_hash
        }).eq("id", change_password.id).execute()
        
        return {"message": "Contraseña actualizada correctamente"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# CRUD para Autores
@app.get("/autores")
def get_autores():
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table("autores").select("*").execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/reports/prestamos/csv")
def report_prestamos_csv(start: Optional[str] = None, end: Optional[str] = None):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    try:
        query = supabase.table("prestamos").select(
            "id_prestamo, id_libro, id_estudiante, fecha_prestamo, fecha_devolucion, estado, libros(titulo), estudiantes(nombre)"
        )
        if start:
            query = query.gte("fecha_prestamo", start)
        if end:
            query = query.lte("fecha_prestamo", end)

        resp = query.execute()
        rows = resp.data or []

        buffer = io.StringIO()
        writer = csv.writer(buffer)
        writer.writerow(["id_prestamo", "libro", "estudiante", "fecha_prestamo", "fecha_devolucion", "estado"])
        for r in rows:
            writer.writerow([
                r.get("id_prestamo"),
                r.get("libros", {}).get("titulo"),
                r.get("estudiantes", {}).get("nombre"),
                r.get("fecha_prestamo"),
                r.get("fecha_devolucion"),
                r.get("estado")
            ])

        buffer.seek(0)
        return StreamingResponse(buffer, media_type="text/csv", headers={"Content-Disposition": "attachment; filename=prestamos.csv"})
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/autores")
def create_autor(autor: AutorModel):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    # Validar que el nombre no esté vacío
    if not autor.nombre or autor.nombre.strip() == "":
        raise HTTPException(status_code=400, detail="El nombre del autor es requerido")

    try:
        data_to_insert = {
            "nombre": autor.nombre.strip()
        }
        # Solo agregar nacionalidad si no está vacía
        if autor.nacionalidad and autor.nacionalidad.strip():
            data_to_insert["nacionalidad"] = autor.nacionalidad.strip()
        
        print(f"Intentando insertar autor: {data_to_insert}")
        response = supabase.table("autores").insert(data_to_insert).execute()
        print(f"Respuesta de Supabase: {response}")
        return response.data
    except Exception as e:
        error_msg = str(e)
        print(f"Error al crear autor: {type(e).__name__}: {error_msg}")
        
        # Proporcionar mensajes de error más claros
        if "id_autor" in error_msg and "not-null constraint" in error_msg:
            raise HTTPException(
                status_code=500, 
                detail="Error de configuración de base de datos: La columna id_autor no tiene auto-incremento configurado. Por favor ejecuta el script FIX_AUTOINCREMENT.sql en Supabase."
            )
        elif "23505" in error_msg or "duplicate" in error_msg.lower():
            raise HTTPException(status_code=400, detail="Ya existe un autor con estos datos")
        else:
            raise HTTPException(status_code=400, detail=f"Error al crear autor: {error_msg}")

@app.get("/autores/{id_autor}")
def get_autor(id_autor: int):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table("autores").select("*").eq("id_autor", id_autor).execute()
        if not response.data:
            raise HTTPException(status_code=404, detail="Autor no encontrado")
        return response.data[0]
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/autores/{id_autor}")
def update_autor(id_autor: int, autor: AutorModel):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    try:
        response = supabase.table("autores").update({
            "nombre": autor.nombre,
            "nacionalidad": autor.nacionalidad
        }).eq("id_autor", id_autor).execute()
        
        if not response.data:
            raise HTTPException(status_code=404, detail="Autor no encontrado")
        return response.data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/autores/{id_autor}")
def delete_autor(id_autor: int):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    try:
        print(f"Intentando eliminar autor con ID: {id_autor}")
        
        # Verificar si el autor existe
        check_response = supabase.table("autores").select("*").eq("id_autor", id_autor).execute()
        if not check_response.data:
            raise HTTPException(status_code=404, detail="Autor no encontrado")
        
        # Eliminar el autor
        response = supabase.table("autores").delete().eq("id_autor", id_autor).execute()
        print(f"Autor eliminado: {response.data}")
        return {"message": "Autor eliminado correctamente", "deleted_id": id_autor}
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error al eliminar autor: {type(e).__name__}: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

# CRUD para Libros
@app.get("/libros")
def get_libros():
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        # Consultar con cantidad
        response = supabase.table("libros").select(
            "id_libro, titulo, anio_publicacion, genero, isbn, cantidad, id_autor, autores(nombre)"
        ).execute()
        
        # Transformar respuesta para incluir el nombre del autor
        libros_con_autor = []
        for libro in response.data:
            libro_dict = {
                "id_libro": libro["id_libro"],
                "titulo": libro["titulo"],
                "anio_publicacion": libro["anio_publicacion"],
                "genero": libro["genero"],
                "isbn": libro["isbn"],
                "cantidad": libro.get("cantidad", 0),  # Ahora trae del DB
                "id_autor": libro["id_autor"],
                "autor_nombre": libro.get("autores", {}).get("nombre") if libro.get("autores") else None
            }
            libros_con_autor.append(libro_dict)
        
        return libros_con_autor
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/libros")
def create_libro(libro: LibroModel):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    # Validar campos requeridos
    if not libro.titulo or libro.titulo.strip() == "":
        raise HTTPException(status_code=400, detail="El título del libro es requerido")
    
    try:
        data_to_insert = {
            "titulo": libro.titulo.strip(),
            "id_autor": libro.id_autor,
            "cantidad": libro.cantidad if libro.cantidad is not None else 0
        }
        # Solo agregar campos opcionales si no están vacíos
        if libro.anio_publicacion:
            data_to_insert["anio_publicacion"] = libro.anio_publicacion
        if libro.genero and libro.genero.strip():
            data_to_insert["genero"] = libro.genero.strip()
        if libro.isbn and libro.isbn.strip():
            data_to_insert["isbn"] = libro.isbn.strip()
        
        response = supabase.table("libros").insert(data_to_insert).execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/libros/{id_libro}")
def get_libro(id_libro: int):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table("libros").select(
            "id_libro, titulo, anio_publicacion, genero, isbn, cantidad, id_autor, autores(nombre)"
        ).eq("id_libro", id_libro).execute()
        
        if not response.data:
            raise HTTPException(status_code=404, detail="Libro no encontrado")
        
        libro = response.data[0]
        return {
            "id_libro": libro["id_libro"],
            "titulo": libro["titulo"],
            "anio_publicacion": libro["anio_publicacion"],
            "genero": libro["genero"],
            "isbn": libro["isbn"],
            "cantidad": libro.get("cantidad", 0),
            "id_autor": libro["id_autor"],
            "autor_nombre": libro.get("autores", {}).get("nombre")
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/libros/{id_libro}")
def update_libro(id_libro: int, libro: LibroModel):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    try:
        update_data = {
            "titulo": libro.titulo,
            "anio_publicacion": libro.anio_publicacion,
            "genero": libro.genero,
            "isbn": libro.isbn,
            "cantidad": libro.cantidad if libro.cantidad is not None else 0,
            "id_autor": libro.id_autor
        }
        
        response = supabase.table("libros").update(update_data).eq("id_libro", id_libro).execute()
        
        if not response.data:
            raise HTTPException(status_code=404, detail="Libro no encontrado")
        return response.data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/libros/{id_libro}")
def delete_libro(id_libro: int):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    try:
        response = supabase.table("libros").delete().eq("id_libro", id_libro).execute()
        return {"message": "Libro eliminado correctamente"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# CRUD para Estudiantes
@app.get("/estudiantes")
def get_estudiantes():
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table("estudiantes").select("*").execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/estudiantes")
def create_estudiante(estudiante: EstudianteModel):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    # Validar campos requeridos
    if not estudiante.nombre or estudiante.nombre.strip() == "":
        raise HTTPException(status_code=400, detail="El nombre del estudiante es requerido")

    try:
        data_to_insert = {
            "nombre": estudiante.nombre.strip()
        }
        # Solo agregar campos opcionales si no están vacíos
        if estudiante.carrera and estudiante.carrera.strip():
            data_to_insert["carrera"] = estudiante.carrera.strip()
        if estudiante.email and estudiante.email.strip():
            data_to_insert["email"] = estudiante.email.strip()
        
        response = supabase.table("estudiantes").insert(data_to_insert).execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/estudiantes/{id_estudiante}")
def get_estudiante(id_estudiante: int):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table("estudiantes").select("*").eq("id_estudiante", id_estudiante).execute()
        if not response.data:
            raise HTTPException(status_code=404, detail="Estudiante no encontrado")
        return response.data[0]
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/estudiantes/{id_estudiante}")
def update_estudiante(id_estudiante: int, estudiante: EstudianteModel):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    try:
        response = supabase.table("estudiantes").update({
            "nombre": estudiante.nombre,
            "carrera": estudiante.carrera,
            "email": estudiante.email
        }).eq("id_estudiante", id_estudiante).execute()
        
        if not response.data:
            raise HTTPException(status_code=404, detail="Estudiante no encontrado")
        return response.data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/estudiantes/{id_estudiante}")
def delete_estudiante(id_estudiante: int):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    try:
        response = supabase.table("estudiantes").delete().eq("id_estudiante", id_estudiante).execute()
        return {"message": "Estudiante eliminado correctamente"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# CRUD para Préstamos
@app.get("/prestamos")
def get_prestamos():
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table("prestamos").select(
            "id_prestamo, id_libro, id_estudiante, fecha_prestamo, fecha_devolucion, estado, libros(titulo), estudiantes(nombre)"
        ).execute()
        
        # Transformar respuesta para incluir títulos y nombres
        prestamos_con_datos = []
        for prestamo in response.data:
            prestamo_dict = {
                "id_prestamo": prestamo["id_prestamo"],
                "id_libro": prestamo["id_libro"],
                "id_estudiante": prestamo["id_estudiante"],
                "fecha_prestamo": prestamo["fecha_prestamo"],
                "fecha_devolucion": prestamo["fecha_devolucion"],
                "estado": prestamo["estado"],
                "libro_titulo": prestamo.get("libros", {}).get("titulo") if prestamo.get("libros") else None,
                "estudiante_nombre": prestamo.get("estudiantes", {}).get("nombre") if prestamo.get("estudiantes") else None
            }
            prestamos_con_datos.append(prestamo_dict)
        
        return prestamos_con_datos
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/prestamos")
def create_prestamo(prestamo: PrestamoModel):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    try:
        # Verificar que el libro existe y tiene stock disponible
        libro_response = supabase.table("libros").select("cantidad, titulo").eq("id_libro", prestamo.id_libro).execute()
        
        if not libro_response.data:
            raise HTTPException(status_code=404, detail="Libro no encontrado")
        
        libro = libro_response.data[0]
        cantidad_disponible = libro.get("cantidad", 0)
        titulo_libro = libro.get("titulo", "Desconocido")
        
        if cantidad_disponible <= 0:
            raise HTTPException(status_code=400, detail=f"No hay copias disponibles de '{titulo_libro}'")
        
        # Crear el préstamo
        data_to_insert = {
            "id_libro": prestamo.id_libro,
            "id_estudiante": prestamo.id_estudiante,
            "fecha_prestamo": prestamo.fecha_prestamo,
            "estado": "Activo"
        }
        # Solo agregar campos opcionales si no están vacíos
        if prestamo.fecha_devolucion:
            data_to_insert["fecha_devolucion"] = prestamo.fecha_devolucion
        if prestamo.estado and prestamo.estado.strip():
            data_to_insert["estado"] = prestamo.estado.strip()
        
        prestamo_response = supabase.table("prestamos").insert(data_to_insert).execute()
        
        # Restar 1 de la cantidad del libro
        nueva_cantidad = cantidad_disponible - 1
        supabase.table("libros").update({"cantidad": nueva_cantidad}).eq("id_libro", prestamo.id_libro).execute()
        
        return prestamo_response.data
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/prestamos/{id_prestamo}")
def get_prestamo(id_prestamo: int):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table("prestamos").select(
            "id_prestamo, id_libro, id_estudiante, fecha_prestamo, fecha_devolucion, estado, libros(titulo), estudiantes(nombre)"
        ).eq("id_prestamo", id_prestamo).execute()
        
        if not response.data:
            raise HTTPException(status_code=404, detail="Préstamo no encontrado")
        
        prestamo = response.data[0]
        return {
            "id_prestamo": prestamo["id_prestamo"],
            "id_libro": prestamo["id_libro"],
            "id_estudiante": prestamo["id_estudiante"],
            "fecha_prestamo": prestamo["fecha_prestamo"],
            "fecha_devolucion": prestamo["fecha_devolucion"],
            "estado": prestamo["estado"],
            "libro_titulo": prestamo.get("libros", {}).get("titulo"),
            "estudiante_nombre": prestamo.get("estudiantes", {}).get("nombre")
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/prestamos/{id_prestamo}")
def update_prestamo(id_prestamo: int, prestamo: PrestamoModel):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    try:
        # Obtener el préstamo actual para verificar si cambia el estado
        prestamo_actual = supabase.table("prestamos").select("estado, id_libro").eq("id_prestamo", id_prestamo).execute()
        
        if not prestamo_actual.data:
            raise HTTPException(status_code=404, detail="Préstamo no encontrado")
        
        prestamo_data = prestamo_actual.data[0]
        estado_anterior = prestamo_data.get("estado")
        id_libro = prestamo_data.get("id_libro")
        
        # Actualizar el préstamo
        response = supabase.table("prestamos").update({
            "id_libro": prestamo.id_libro,
            "id_estudiante": prestamo.id_estudiante,
            "fecha_prestamo": prestamo.fecha_prestamo,
            "fecha_devolucion": prestamo.fecha_devolucion,
            "estado": prestamo.estado
        }).eq("id_prestamo", id_prestamo).execute()
        
        if not response.data:
            raise HTTPException(status_code=404, detail="Préstamo no encontrado")
        
        # Si el estado cambió a "Devuelto", sumar 1 a la cantidad del libro
        if estado_anterior != "Devuelto" and prestamo.estado == "Devuelto":
            libro_response = supabase.table("libros").select("cantidad").eq("id_libro", id_libro).execute()
            if libro_response.data:
                cantidad_actual = libro_response.data[0].get("cantidad", 0)
                nueva_cantidad = cantidad_actual + 1
                supabase.table("libros").update({"cantidad": nueva_cantidad}).eq("id_libro", id_libro).execute()
        
        return response.data
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/prestamos/{id_prestamo}")
def delete_prestamo(id_prestamo: int):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    try:
        response = supabase.table("prestamos").delete().eq("id_prestamo", id_prestamo).execute()
        return {"message": "Préstamo eliminado correctamente"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# CRUD para Usuarios
def hash_password(password: str) -> str:
    """Genera un hash SHA256 de la contraseña"""
    return hashlib.sha256(password.encode()).hexdigest()

@app.get("/usuarios")
def get_usuarios():
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table("usuarios").select("id, usuario, email, rol, estado, fecha_creacion").execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/usuarios")
def create_usuario(usuario: UsuarioModel):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    # Validar campos requeridos
    if not usuario.usuario or usuario.usuario.strip() == "":
        raise HTTPException(status_code=400, detail="El nombre de usuario es requerido")
    if not usuario.email or usuario.email.strip() == "":
        raise HTTPException(status_code=400, detail="El email es requerido")
    if not usuario.password or usuario.password.strip() == "":
        raise HTTPException(status_code=400, detail="La contraseña es requerida")

    try:
        password_hash = hash_password(usuario.password)
        
        data_to_insert = {
            "usuario": usuario.usuario.strip(),
            "email": usuario.email.strip(),
            "password_hash": password_hash,
            "rol": usuario.rol or "usuario",
            "estado": usuario.estado if usuario.estado is not None else 1
        }
        
        response = supabase.table("usuarios").insert(data_to_insert).execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/usuarios/{id}")
def get_usuario(id: int):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table("usuarios").select("id, usuario, email, rol, estado, fecha_creacion").eq("id", id).execute()
        if not response.data:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        return response.data[0]
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/usuarios/{id}")
def update_usuario(id: int, usuario: UsuarioModel):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    try:
        update_data = {
            "usuario": usuario.usuario,
            "email": usuario.email,
            "rol": usuario.rol,
            "estado": usuario.estado
        }
        
        # Solo actualizar password si se proporciona
        if usuario.password:
            update_data["password_hash"] = hash_password(usuario.password)
        
        response = supabase.table("usuarios").update(update_data).eq("id", id).execute()
        
        if not response.data:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        return response.data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/usuarios/{id}")
def delete_usuario(id: int):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    try:
        response = supabase.table("usuarios").delete().eq("id", id).execute()
        return {"message": "Usuario eliminado correctamente"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/get_data/{table_name}")
def get_data(table_name: str):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table(table_name).select("*").execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/insert_data/{table_name}")
def insert_data(table_name: str, item: dict):
    # Accepts arbitrary dict for now to be generic
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")

    try:
        response = supabase.table(table_name).insert(item).execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
