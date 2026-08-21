from pydantic import BaseModel
from typing import Optional

# --- ESQUEMAS PARA USUARIO ---
class UsuarioCreate(BaseModel):
    nombre: str
    email: str

class UsuarioResponse(UsuarioCreate):
    id: int


# --- ESQUEMAS PARA TAREA ---
class TareaCreate(BaseModel):
    titulo: str
    descripcion: Optional[str] = None
    usuario_id: int  # Para asociar con un usuario existente

class TareaResponse(TareaCreate):
    id: int


# --- ESQUEMAS PARA ACTIVIDAD ---
class ActividadCreate(BaseModel):
    descripcion: str

class ActividadStatusUpdate(BaseModel):
    completada: bool

class ActividadResponse(ActividadCreate):
    id: int
    tarea_id: int
    completada: bool