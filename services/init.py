# services/__init__.py

# Esto hace que los módulos dentro de services sean importables
from . import user_services

# También puedes exponer funciones específicas si quieres
from .user_services import crear_usuario_simple, listar_usuarios

# Lista de lo que se exporta cuando se hace 'from services import *'
__all__ = [
    'crear_usuario_simple',
    'listar_usuarios',
    'user_services'
]