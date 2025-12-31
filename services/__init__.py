# services/__init__.py

# Esto hace que los módulos dentro de services sean importables
from . import user_services

# También puedes exponer funciones específicas si quieres


from .user_services import (
    crear_usuario_simple,
    obtener_usuario,
    listar_usuarios,
    actualizar_usuario,
    eliminar_usuario,
    autenticar_usuario
)

from .task_services import (
    crear_tarea,
    obtener_tarea,
    listar_tareas,
    actualizar_tarea,
    eliminar_tarea
)

from .status_services import (
    crear_status,
    listar_status,
    obtener_status
)

# Lista de lo que se exporta cuando se hace 'from services import *'
__all__ = [
    # Usuarios
    'crear_usuario_simple',
    'obtener_usuario',
    'listar_usuarios',
    'actualizar_usuario',
    'eliminar_usuario',
    'autenticar_usuario'
    
    # Tareas
    'crear_tarea',
    'obtener_tarea',
    'listar_tareas',
    'actualizar_tarea',
    'eliminar_tarea',
    
    # Status
    'crear_status',
    'listar_status',
    'obtener_status'
]   