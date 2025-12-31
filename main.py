import services.user_services as user_service
from typing import Union

from fastapi import FastAPI


app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/crear-usuario")
def crear_usuario_endpoint(username: str, password: str):
    """
    Endpoint simple para crear usuario
    Ejemplo: /crear-usuario?username=juan&password=123
    """
    resultado = user_service.crear_usuario_simple(username, password)
    return resultado



@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}