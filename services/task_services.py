# services/task_services.py
from db.database import SessionLocal
from models import Task, User
from typing import Optional

# ========== CRUD TAREAS ==========

def crear_tarea(user_id: int, title: str, description: Optional[str] = None, 
                status: int = 1):
    """CREATE: Crear nueva tarea"""
    db = SessionLocal()
    
    try:
        # Verificar que el usuario existe y está activo
        usuario = db.query(User).filter(
            User.id == user_id, 
            User.status == True
        ).first()
        if not usuario:
            return {"error": "Usuario no existe o está inactivo"}
        
        # Validar longitud del título
        if len(title) > 150:
            title = title[:150]
        
        # Validar longitud de la descripción
        if description and len(description) > 255:
            description = description[:255]
        
        # Crear tarea
        nueva_tarea = Task(
            user_id=user_id,
            title=title,
            description=description,
            status=status  # default 1
        )
        
        db.add(nueva_tarea)
        db.commit()
        db.refresh(nueva_tarea)
        
        return {
            "success": True,
            "id": nueva_tarea.id,
            "title": nueva_tarea.title,
            "user_id": nueva_tarea.user_id,
            "status": nueva_tarea.status,
            "created_at": str(nueva_tarea.created_at)
        }
        
    except Exception as e:
        db.rollback()
        return {"error": str(e)}
    finally:
        db.close()

def obtener_tarea(task_id: int):
    """READ: Obtener tarea por ID"""
    db = SessionLocal()
    
    try:
        tarea = db.query(Task).filter(Task.id == task_id).first()
        
        if not tarea:
            return {"error": "Tarea no encontrada"}
        
        return {
            "id": tarea.id,
            "title": tarea.title,
            "description": tarea.description,
            "status": tarea.status,
            "user_id": tarea.user_id,
            "created_at": str(tarea.created_at)
        }
        
    finally:
        db.close()

def listar_tareas(user_id: Optional[int] = None, status: Optional[int] = None, 
                  skip: int = 0, limit: int = 100):
    """READ: Listar tareas (con filtros)"""
    db = SessionLocal()
    
    try:
        query = db.query(Task)
        
        # Filtrar por usuario si se especifica
        if user_id is not None:
            query = query.filter(Task.user_id == user_id)
        
        # Filtrar por status si se especifica
        if status is not None:
            query = query.filter(Task.status == status)
        
        tareas = query.offset(skip).limit(limit).all()
        
        resultado = []
        for tarea in tareas:
            resultado.append({
                "id": tarea.id,
                "title": tarea.title,
                "description": tarea.description,
                "status": tarea.status,
                "user_id": tarea.user_id,
                "created_at": str(tarea.created_at)
            })
        
        return {
            "total": len(tareas),
            "skip": skip,
            "limit": limit,
            "tareas": resultado
        }
        
    finally:
        db.close()

def actualizar_tarea(task_id: int, title: Optional[str] = None, 
                    description: Optional[str] = None, status: Optional[int] = None):
    """UPDATE: Actualizar tarea"""
    db = SessionLocal()
    
    try:
        tarea = db.query(Task).filter(Task.id == task_id).first()
        
        if not tarea:
            return {"error": "Tarea no encontrada"}
        
        # Actualizar solo los campos proporcionados
        if title is not None:
            if len(title) > 150:
                title = title[:150]
            tarea.title = title
        
        if description is not None:
            if len(description) > 255:
                description = description[:255]
            tarea.description = description
        
        if status is not None:
            tarea.status = status
        
        db.commit()
        
        return {
            "success": True,
            "id": tarea.id,
            "title": tarea.title,
            "status": tarea.status
        }
        
    except Exception as e:
        db.rollback()
        return {"error": str(e)}
    finally:
        db.close()

def eliminar_tarea(task_id: int):
    """DELETE: Eliminar tarea"""
    db = SessionLocal()
    
    try:
        tarea = db.query(Task).filter(Task.id == task_id).first()
        
        if not tarea:
            return {"error": "Tarea no encontrada"}
        
        db.delete(tarea)
        db.commit()
        
        return {
            "success": True,
            "message": f"Tarea {task_id} eliminada",
            "id": task_id
        }
        
    except Exception as e:
        db.rollback()
        return {"error": str(e)}
    finally:
        db.close()