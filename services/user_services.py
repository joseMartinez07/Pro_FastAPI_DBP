from db.database import SessionLocal
import sys
import os
from models import User, Task

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def crear_usuario_simple(username: str, password: str):
    """
    Función simple que crea un usuario y una tarea inicial
    """
    # Crear sesión de base de datos
    db = SessionLocal()
    
    try:
        # 1. Crear usuario
        new_user = User(
            username=username,
            password=password  # Nota: Deberías usar hash aquí
        )
        
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        # 2. Crear tarea inicial para ese usuario
        new_task = Task(
            user_id=new_user.id,
            title=f"Primera tarea de {username}",
            description="Tarea creada automáticamente al registrar usuario",
            status=1
        )
        
        db.add(new_task)
        db.commit()
        
        # 3. Preparar respuesta
        respuesta = {
            "id": new_user.id,
            "username": new_user.username,
            "mensaje": "Usuario creado exitosamente",
            "tarea_inicial": {
                "id": new_task.id,
                "title": new_task.title,
                "status": new_task.status
            }
        }
        
        return respuesta
        
    except Exception as e:
        # Si hay error, revertir cambios
        db.rollback()
        return {"error": f"No se pudo crear usuario: {str(e)}"}
    
    finally:
        # Cerrar sesión
        db.close()

def listar_usuarios():
    """
    Función simple que lista todos los usuarios
    """
    db = SessionLocal()
    
    try:
        usuarios = db.query(User).all()
        
        resultado = []
        for user in usuarios:
            resultado.append({
                "id": user.id,
                "username": user.username,
                "fecha_creacion": str(user.created_at)
            })
        
        return resultado
        
    finally:
        db.close()