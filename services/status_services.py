# services/status_services.py
from db.database import SessionLocal
from models import Status

def crear_status(description: str):
    """CREATE: Crear nuevo estado"""
    db = SessionLocal()
    
    try:
        # Validar longitud
        if len(description) > 100:
            description = description[:100]
        
        nuevo_status = Status(description=description)
        
        db.add(nuevo_status)
        db.commit()
        db.refresh(nuevo_status)
        
        return {
            "success": True,
            "id_st": nuevo_status.id_st,
            "description": nuevo_status.description
        }
        
    except Exception as e:
        db.rollback()
        return {"error": str(e)}
    finally:
        db.close()

def listar_status():
    """READ: Listar todos los estados"""
    db = SessionLocal()
    
    try:
        estados = db.query(Status).all()
        
        resultado = []
        for estado in estados:
            resultado.append({
                "id_st": estado.id_st,
                "description": estado.description
            })
        
        return {
            "total": len(estados),
            "status": resultado
        }
        
    finally:
        db.close()

def obtener_status(id_st: int):
    """READ: Obtener estado por ID"""
    db = SessionLocal()
    
    try:
        estado = db.query(Status).filter(Status.id_st == id_st).first()
        
        if not estado:
            return {"error": "Estado no encontrado"}
        
        return {
            "id_st": estado.id_st,
            "description": estado.description
        }
        
    finally:
        db.close()