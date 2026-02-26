# CONFIGURACIÓN PARA SQL SERVER

Si deseas usar SQL Server directamente en lugar de Supabase, aquí se proporciona una alternativa.

## Instalación de dependencias

Primero, instala el driver de SQL Server para Python:

```bash
pip install pyodbc python-dotenv
```

O agrega a `requirements.txt`:
```
pyodbc==4.0.35
python-dotenv==0.19.0
```

## Archivo de configuración (.env)

Crea un archivo `.env` en la raíz del proyecto:

```
DATABASE_SERVER=tu_servidor
DATABASE_NAME=tu_base_datos
DATABASE_USER=tu_usuario
DATABASE_PASSWORD=tu_contraseña
DATABASE_PORT=1433
```

## Código alternativo para main.py

Si prefieres usar SQL Server, reemplaza las secciones de conexión de Supabase con:

```python
import pyodbc
import os
from dotenv import load_dotenv

load_dotenv()

# Configuración de conexión a SQL Server
def get_db_connection():
    server = os.getenv('DATABASE_SERVER')
    database = os.getenv('DATABASE_NAME')
    username = os.getenv('DATABASE_USER')
    password = os.getenv('DATABASE_PASSWORD')
    
    conn_str = f'DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE={database};UID={username};PWD={password}'
    return pyodbc.connect(conn_str)

# Endpoints para usuarios con SQL Server
@app.get("/usuarios")
def get_usuarios():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, usuario, email, rol, estado, fecha_creacion FROM usuarios')
        columns = [column[0] for column in cursor.description]
        usuarios = [dict(zip(columns, row)) for row in cursor.fetchall()]
        cursor.close()
        conn.close()
        return usuarios
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/usuarios")
def create_usuario(usuario: UsuarioModel):
    try:
        if not usuario.password:
            raise HTTPException(status_code=400, detail="La contraseña es requerida para nuevos usuarios")
        
        password_hash = hash_password(usuario.password)
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO usuarios (usuario, email, password_hash, rol, estado) VALUES (?, ?, ?, ?, ?)',
            (usuario.usuario, usuario.email, password_hash, usuario.rol, usuario.estado)
        )
        conn.commit()
        cursor.execute('SELECT @@IDENTITY')
        user_id = cursor.fetchone()[0]
        cursor.close()
        conn.close()
        
        return {"id": user_id, "message": "Usuario creado correctamente"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/usuarios/{id}")
def get_usuario(id: int):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, usuario, email, rol, estado, fecha_creacion FROM usuarios WHERE id = ?', (id,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if not row:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        
        columns = [column[0] for column in cursor.description]
        return dict(zip(columns, row))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/usuarios/{id}")
def update_usuario(id: int, usuario: UsuarioModel):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        if usuario.password:
            password_hash = hash_password(usuario.password)
            cursor.execute(
                'UPDATE usuarios SET usuario = ?, email = ?, password_hash = ?, rol = ?, estado = ? WHERE id = ?',
                (usuario.usuario, usuario.email, password_hash, usuario.rol, usuario.estado, id)
            )
        else:
            cursor.execute(
                'UPDATE usuarios SET usuario = ?, email = ?, rol = ?, estado = ? WHERE id = ?',
                (usuario.usuario, usuario.email, usuario.rol, usuario.estado, id)
            )
        
        conn.commit()
        
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        
        cursor.close()
        conn.close()
        
        return {"message": "Usuario actualizado correctamente"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/usuarios/{id}")
def delete_usuario(id: int):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM usuarios WHERE id = ?', (id,))
        conn.commit()
        
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        
        cursor.close()
        conn.close()
        
        return {"message": "Usuario eliminado correctamente"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
```

## Ejecución

1. Asegúrate de tener SQL Server corriendo
2. Configura el archivo `.env` con tus credenciales
3. Ejecuta el script SQL para crear la tabla
4. Inicia el servidor: `python main.py`

## Notas Importantes

- Asegúrate de instalar "ODBC Driver 17 for SQL Server" en tu sistema
- Las consultas SQL están preparadas con placeholders (?) para prevenir SQL injection
- El puerto predeterminado de SQL Server es 1433
