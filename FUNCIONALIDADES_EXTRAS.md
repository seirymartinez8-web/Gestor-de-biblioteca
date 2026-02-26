# 🎁 Funcionalidades Extras (Opcionales)

Aquí se incluyen funcionalidades adicionales que puedes agregar fácilmente al CRUD.

## 1. 🔍 Búsqueda y Filtrado

### Backend - Agregar a main.py

```python
@app.get("/usuarios/search/{query}")
def search_usuarios(query: str):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table("usuarios").select("id, usuario, email, rol, estado, fecha_creacion").ilike("usuario", f"%{query}%").execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/usuarios/rol/{rol}")
def get_usuarios_by_rol(rol: str):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table("usuarios").select("id, usuario, email, rol, estado, fecha_creacion").eq("rol", rol).execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
```

### Frontend - Agregar a UsuariosCRUD.vue (en script setup)

```javascript
const searchQuery = ref('')

const filteredUsuarios = computed(() => {
  if (!searchQuery.value) return usuarios.value
  return usuarios.value.filter(u => 
    u.usuario.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
    u.email.toLowerCase().includes(searchQuery.value.toLowerCase())
  )
})
```

### Template

```html
<div class="search-box" style="margin-bottom: 20px;">
  <input 
    v-model="searchQuery" 
    type="text" 
    placeholder="🔍 Buscar por usuario o email..." 
    style="padding: 10px; width: 100%; max-width: 400px; border: 1px solid #ddd; border-radius: 4px;"
  />
</div>

<!-- En la tabla, reemplaza v-for="usuario in usuarios" con: -->
<!-- v-for="usuario in filteredUsuarios" -->
```

---

## 2. 📊 Estadísticas de Usuarios

### Backend

```python
@app.get("/usuarios/stats/summary")
def get_usuarios_stats():
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table("usuarios").select("*").execute()
        usuarios = response.data
        
        total = len(usuarios)
        activos = len([u for u in usuarios if u['estado'] == 1])
        inactivos = len([u for u in usuarios if u['estado'] == 0])
        admins = len([u for u in usuarios if u['rol'] == 'admin'])
        moderadores = len([u for u in usuarios if u['rol'] == 'moderador'])
        
        return {
            "total": total,
            "activos": activos,
            "inactivos": inactivos,
            "por_rol": {
                "admin": admins,
                "moderador": moderadores,
                "usuario": total - admins - moderadores
            }
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
```

---

## 3. 📥 Importar/Exportar CSV

### Backend - Exportar

```python
from fastapi.responses import FileResponse
import csv
from io import StringIO

@app.get("/usuarios/export/csv")
def export_usuarios_csv():
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table("usuarios").select("id, usuario, email, rol, estado, fecha_creacion").execute()
        usuarios = response.data
        
        output = StringIO()
        writer = csv.DictWriter(output, fieldnames=['id', 'usuario', 'email', 'rol', 'estado', 'fecha_creacion'])
        writer.writeheader()
        writer.writerows(usuarios)
        
        return {"csv": output.getvalue()}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
```

### Frontend - Botón de Exportar

```html
<button @click="exportarCSV" class="btn btn-secondary" style="margin-left: 10px;">
  📥 Exportar CSV
</button>
```

```javascript
const exportarCSV = () => {
  const headers = ['ID', 'Usuario', 'Email', 'Rol', 'Estado', 'Fecha Creación'];
  const rows = usuarios.value.map(u => [
    u.id,
    u.usuario,
    u.email,
    u.rol,
    u.estado ? 'Activo' : 'Inactivo',
    u.fecha_creacion
  ]);
  
  let csv = headers.join(',') + '\n';
  rows.forEach(row => {
    csv += row.join(',') + '\n';
  });
  
  const blob = new Blob([csv], { type: 'text/csv' });
  const url = window.URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = 'usuarios.csv';
  a.click();
}
```

---

## 4. 🔐 Validador de Contraseña Fuerte

### Backend

```python
import re

def validate_password_strength(password: str) -> dict:
    """
    Valida la fortaleza de una contraseña
    Retorna: {valid: bool, message: str, score: 0-5}
    """
    score = 0
    feedback = []
    
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Mínimo 8 caracteres")
    
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Incluir minúsculas")
    
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Incluir mayúsculas")
    
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Incluir números")
    
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Incluir caracteres especiales")
    
    return {
        "valid": score >= 3,
        "score": score,
        "feedback": feedback
    }

@app.post("/usuarios/validate-password")
def validate_password(password: str):
    return validate_password_strength(password)
```

---

## 5. 📧 Validación de Email

### Backend

```python
import re

def is_valid_email(email: str) -> bool:
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# En create_usuario y update_usuario:
if not is_valid_email(usuario.email):
    raise HTTPException(status_code=400, detail="Email inválido")
```

---

## 6. ⏱️ Paginación

### Backend

```python
@app.get("/usuarios/paginated")
def get_usuarios_paginated(page: int = 1, limit: int = 10):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        offset = (page - 1) * limit
        response = supabase.table("usuarios").select("id, usuario, email, rol, estado, fecha_creacion").range(offset, offset + limit - 1).execute()
        
        total_response = supabase.table("usuarios").select("id", count="exact").execute()
        total = len(total_response.data)
        
        return {
            "data": response.data,
            "total": total,
            "page": page,
            "limit": limit,
            "pages": (total + limit - 1) // limit
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
```

---

## 7. 🔔 Notificaciones de Actividad

### Backend

```python
from datetime import datetime

class AuditLog(BaseModel):
    usuario_id: int
    accion: str
    tabla: str
    detalles: str

@app.post("/audit/log")
def create_audit_log(log: AuditLog):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table("audit_logs").insert({
            "usuario_id": log.usuario_id,
            "accion": log.accion,
            "tabla": log.tabla,
            "detalles": log.detalles,
            "fecha": datetime.now().isoformat()
        }).execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
```

---

## 8. 🎯 Cambio de Contraseña para el Usuario

### Backend

```python
class ChangePasswordModel(BaseModel):
    user_id: int
    password_actual: str
    password_nueva: str

@app.post("/usuarios/change-password")
def change_password(data: ChangePasswordModel):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        # Obtener usuario actual
        response = supabase.table("usuarios").select("password_hash").eq("id", data.user_id).execute()
        if not response.data:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        
        usuario = response.data[0]
        
        # Verificar contraseña actual
        if usuario["password_hash"] != hash_password(data.password_actual):
            raise HTTPException(status_code=401, detail="Contraseña actual incorrecta")
        
        # Actualizar contraseña
        new_hash = hash_password(data.password_nueva)
        supabase.table("usuarios").update({"password_hash": new_hash}).eq("id", data.user_id).execute()
        
        return {"message": "Contraseña actualizada correctamente"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
```

---

## 9. 🔐 Recuperación de Contraseña

### Backend

```python
import secrets
from datetime import datetime, timedelta

@app.post("/usuarios/forgot-password")
def forgot_password(email: str):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table("usuarios").select("id").eq("email", email).execute()
        if not response.data:
            # No revelar si el email existe
            return {"message": "Si el email existe, recibirá instrucciones"}
        
        # Generar token de reset
        reset_token = secrets.token_urlsafe(32)
        expiry = datetime.now() + timedelta(hours=1)
        
        supabase.table("password_resets").insert({
            "user_id": response.data[0]["id"],
            "token": reset_token,
            "expires_at": expiry.isoformat()
        }).execute()
        
        # TODO: Enviar email con enlace
        # send_reset_email(email, reset_token)
        
        return {"message": "Si el email existe, recibirá instrucciones"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
```

---

## 10. 📱 Autenticación JWT

### Backend

```python
from datetime import datetime, timedelta
from jose import JWTError, jwt

SECRET_KEY = "tu-clave-secreta-aqui"
ALGORITHM = "HS256"

def create_access_token(user_id: int, expires_delta: timedelta = None):
    if expires_delta is None:
        expires_delta = timedelta(days=7)
    
    expire = datetime.utcnow() + expires_delta
    to_encode = {"sub": str(user_id), "exp": expire}
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

class LoginModel(BaseModel):
    usuario: str
    password: str

@app.post("/usuarios/login")
def login(credentials: LoginModel):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized")
    
    try:
        response = supabase.table("usuarios").select("id, password_hash, rol").eq("usuario", credentials.usuario).execute()
        
        if not response.data:
            raise HTTPException(status_code=401, detail="Usuario o contraseña incorrectos")
        
        usuario = response.data[0]
        if usuario["password_hash"] != hash_password(credentials.password):
            raise HTTPException(status_code=401, detail="Usuario o contraseña incorrectos")
        
        access_token = create_access_token(usuario["id"])
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user_id": usuario["id"],
            "rol": usuario["rol"]
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
```

---

## Instalación de Dependencias Adicionales

Si implementas algunas de estas funcionalidades, necesitarás:

```bash
pip install python-jose[cryptography] python-dotenv
```

O agrega a `requirements.txt`:
```
python-jose[cryptography]==3.3.0
python-dotenv==0.19.0
```

---

## 📚 Cuál Implementar Primero

1. **Búsqueda** ⭐⭐⭐ - Muy útil, fácil
2. **Estadísticas** ⭐⭐ - Interesante para reportes
3. **Exportar CSV** ⭐⭐⭐ - Muy demandado
4. **Validación de Email** ⭐⭐⭐ - Importante
5. **Cambio de Contraseña** ⭐⭐⭐ - Esencial para seguridad
6. **JWT** ⭐⭐⭐⭐ - Crítico para producción

---

¡Elige las que más necesites e implementa primero las de mayor prioridad!
