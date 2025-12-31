import services
import services.user_services as user_service
from typing import Optional, Union

from fastapi import FastAPI, HTTPException, Query


app = FastAPI()

@app.get("/crear-usuario")
def crear_usuario(username: str, password: str):
    """
    Ejemplo: http://localhost:8000/crear-usuario?username=juan&password=123
    """
    resultado = user_service.crear_usuario_simple(username, password)
    return resultado

@app.get("/usuarios/{user_id}")
def obtener_usuario_endpoint(user_id: int):
    """Obtener usuario por ID"""
    resultado = services.obtener_usuario(user_id)
    
    if "error" in resultado:
        raise HTTPException(status_code=404, detail=resultado["error"])
    
    return resultado

@app.get("/usuarios")
def listar_usuarios_endpoint(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    activos: bool = Query(True)
):
    """Listar usuarios"""
    return services.listar_usuarios(skip=skip, limit=limit, activos=activos)

@app.put("/usuarios/{user_id}")
def actualizar_usuario_endpoint(
    user_id: int,
    username: Optional[str] = None,
    password: Optional[str] = None,
    status: Optional[bool] = None
):
    """Actualizar usuario"""
    resultado = services.actualizar_usuario(user_id, username, password, status)
    
    if "error" in resultado:
        raise HTTPException(status_code=404, detail=resultado["error"])
    
    return resultado

@app.delete("/usuarios/{user_id}")
def eliminar_usuario_endpoint(user_id: int):
    """Eliminar usuario (cambia status a False)"""
    resultado = services.eliminar_usuario(user_id)
    
    if "error" in resultado:
        raise HTTPException(status_code=404, detail=resultado["error"])
    
    return resultado

@app.post("/login")
def login_endpoint(username: str, password: str):
    """Autenticar usuario"""
    resultado = services.autenticar_usuario(username, password)
    
    if "error" in resultado:
        raise HTTPException(status_code=401, detail=resultado["error"])
    
    return resultado
## ========== TAREAS ==========
#
#@app.post("/tareas")
#def crear_tarea_endpoint(
#    user_id: int,
#    title: str,
#    description: Optional[str] = None,
#    status: int = Query(1, ge=1, le=3)
#):
#    """Crear tarea"""
#    resultado = services.crear_tarea(user_id, title, description, status)
#    
#    if "error" in resultado:
#        raise HTTPException(status_code=400, detail=resultado["error"])
#    
#    return resultado
#
#@app.get("/tareas/{task_id}")
#def obtener_tarea_endpoint(task_id: int):
#    """Obtener tarea por ID"""
#    resultado = services.obtener_tarea(task_id)
#    
#    if "error" in resultado:
#        raise HTTPException(status_code=404, detail=resultado["error"])
#    
#    return resultado
#
#@app.get("/tareas")
#def listar_tareas_endpoint(
#    user_id: Optional[int] = None,
#    status: Optional[int] = None,
#    skip: int = Query(0, ge=0),
#    limit: int = Query(100, ge=1, le=500)
#):
#    """Listar tareas con filtros"""
#    return services.listar_tareas(user_id=user_id, status=status, skip=skip, limit=limit)
#
#@app.put("/tareas/{task_id}")
#def actualizar_tarea_endpoint(
#    task_id: int,
#    title: Optional[str] = None,
#    description: Optional[str] = None,
#    status: Optional[int] = None
#):
#    """Actualizar tarea"""
#    resultado = services.actualizar_tarea(task_id, title, description, status)
#    
#    if "error" in resultado:
#        raise HTTPException(status_code=404, detail=resultado["error"])
#    
#    return resultado
#
#@app.delete("/tareas/{task_id}")
#def eliminar_tarea_endpoint(task_id: int):
#    """Eliminar tarea"""
#    resultado = services.eliminar_tarea(task_id)
#    
#    if "error" in resultado:
#        raise HTTPException(status_code=404, detail=resultado["error"])
#    
#    return resultado
#
## ========== STATUS ==========
#
#@app.post("/status")
#def crear_status_endpoint(description: str):
#    """Crear nuevo estado"""
#    resultado = services.crear_status(description)
#    
#    if "error" in resultado:
#        raise HTTPException(status_code=400, detail=resultado["error"])
#    
#    return resultado
#
#@app.get("/status")
#def listar_status_endpoint():
#    """Listar todos los estados"""
#    return services.listar_status()
#
#@app.get("/status/{id_st}")
#def obtener_status_endpoint(id_st: int):
#    """Obtener estado por ID"""
#    resultado = services.obtener_status(id_st)
#    
#    if "error" in resultado:
#        raise HTTPException(status_code=404, detail=resultado["error"])
#    
#    return resultado