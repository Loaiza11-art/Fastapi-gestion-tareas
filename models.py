from datetime import date
from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional

# --- ESQUEMAS PARA USUARIO ---
class UsuarioCreate(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=50)
    correo: EmailStr

class UsuarioResponse(UsuarioCreate):
    id: int


# --- ESQUEMAS PARA TAREA ---
class TareaCreate(BaseModel):
    nombre: str = Field(..., min_length=1)
    descripcion: Optional[str] = None
    estado: str = "Pendiente"
    porcentaje_avance: float = Field(0.0, ge=0, le=100)
    fecha_inicio: date
    fecha_final: date
    usuario_id: int

class TareaResponse(TareaCreate):
    id: int

    class Config:
        from_attributes = True

# --- ESQUEMAS PARA ACTIVIDAD ---
class ActividadCreate(BaseModel):
    nombre: str = Field(..., min_length=1)
    descripcion: Optional[str] = None
    estado: str = "Pendiente"
    fecha: date
    completada: bool = False

class ActividadResponse(ActividadCreate):
    id: int
    tarea_id: int

    class Config:
        from_attributes = True

# --- RESPUESTA INTEGRADA ---
class UsuarioConTareasResponse(UsuarioResponse):
    tareas: List[TareaResponse] = []