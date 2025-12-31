import hashlib
from typing import Optional
from db.database import SessionLocal
import sys
import os
from models import User, Task

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def crear_usuario_simple(username: str, password: str):
    """CREATE: Crear nuevo usuario"""
    db = SessionLocal()
    
    try:
        # Verificar si el usuario ya existe
        existe = db.query(User).filter(User.username == username).first()
        if existe:
            return {"error": "El nombre de usuario ya existe"}
        
        # Hash simple de la contraseña (para varchar(50))
        # IMPORTANTE: Esto es solo para ejemplo. En producción usa bcrypt
        password_hash = hashlib.md5(password.encode()).hexdigest()
        
        if len(password_hash) > 50:
            password_hash = password_hash[:50]  # Asegurar que entre en varchar(50)
        
        # Crear usuario
        nuevo_usuario = User(
            username=username,
            password=password_hash,  # Usar el hash
            status=True  # DEFAULT true
        )
        
        db.add(nuevo_usuario)
        db.commit()
        db.refresh(nuevo_usuario)
        
        return {
            "success": True,
            "id": nuevo_usuario.id,
            "username": nuevo_usuario.username,
            "status": nuevo_usuario.status,
            "created_at": str(nuevo_usuario.created_at)
        }
        
    except Exception as e:
        db.rollback()
        return {"error": str(e)}
    finally:
        db.close()

def obtener_usuario(user_id: int):
    """READ: Obtener un usuario por ID"""
    db = SessionLocal()
    
    try:
        usuario = db.query(User).filter(User.id == user_id).first()
        
        if not usuario:
            return {"error": "Usuario no encontrado"}
        
        return {
            "id": usuario.id,
            "username": usuario.username,
            "status": usuario.status,
            "created_at": str(usuario.created_at)
        }
        
    finally:
        db.close()

def listar_usuarios(skip: int = 0, limit: int = 100, activos: bool = True):
    """READ: Listar todos los usuarios"""
    db = SessionLocal()
    
    try:
        query = db.query(User)
        
        # Filtrar por status si se solicita
        if activos:
            query = query.filter(User.status == True)
        
        usuarios = query.offset(skip).limit(limit).all()
        
        resultado = []
        for usuario in usuarios:
            resultado.append({
                "id": usuario.id,
                "username": usuario.username,
                "status": usuario.status,
                "created_at": str(usuario.created_at)
            })
        
        return {
            "total": len(usuarios),
            "skip": skip,
            "limit": limit,
            "usuarios": resultado
        }
        
    finally:
        db.close()

def actualizar_usuario(user_id: int, username: Optional[str] = None, 
                      password: Optional[str] = None, status: Optional[bool] = None):
    """UPDATE: Actualizar datos de usuario"""
    db = SessionLocal()
    
    try:
        usuario = db.query(User).filter(User.id == user_id).first()
        
        if not usuario:
            return {"error": "Usuario no encontrado"}
        
        # Actualizar solo los campos proporcionados
        if username is not None:
            usuario.username = username
        if password is not None:
            # Hash de la nueva contraseña
            password_hash = hashlib.md5(password.encode()).hexdigest()
            if len(password_hash) > 50:
                password_hash = password_hash[:50]
            usuario.password = password_hash
        if status is not None:
            usuario.status = status
        
        db.commit()
        
        return {
            "success": True,
            "id": usuario.id,
            "username": usuario.username,
            "status": usuario.status
        }
        
    except Exception as e:
        db.rollback()
        return {"error": str(e)}
    finally:
        db.close()

def eliminar_usuario(user_id: int):
    """DELETE: Eliminar un usuario (cambiar status a False)"""
    db = SessionLocal()
    
    try:
        usuario = db.query(User).filter(User.id == user_id).first()
        
        if not usuario:
            return {"error": "Usuario no encontrado"}
        
        # Cambiar status a False (eliminación lógica)
        usuario.status = False
        db.commit()
        
        return {
            "success": True,
            "message": f"Usuario {user_id} desactivado",
            "id": usuario.id,
            "username": usuario.username
        }
        
    except Exception as e:
        db.rollback()
        return {"error": str(e)}
    finally:
        db.close()

def autenticar_usuario(username: str, password: str):
    """Autenticar usuario (login)"""
    db = SessionLocal()
    
    try:
        usuario = db.query(User).filter(
            User.username == username, 
            User.status == True
        ).first()
        
        if not usuario:
            return {"error": "Usuario no encontrado o inactivo"}
        
        # Verificar contraseña
        password_hash = hashlib.md5(password.encode()).hexdigest()
        if len(password_hash) > 50:
            password_hash = password_hash[:50]
        
        if usuario.password != password_hash:
            return {"error": "Contraseña incorrecta"}
        
        return {
            "success": True,
            "id": usuario.id,
            "username": usuario.username,
            "message": "Autenticación exitosa"
        }
        
    finally:
        db.close()