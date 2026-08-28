from datetime import date
from typing import List, Optional
from sqlmodel import SQLModel, Field, Relationship

# --- MODELOS DE BASE DE DATOS (ORM) ---

class UsuarioBase(SQLModel):
    nombre: str = Field(min_length=3, max_length=50)
    correo: str = Field(unique=True, index=True)

class Usuario(UsuarioBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    tareas: List["Tarea"] = Relationship(back_populates="usuario")

class TareaBase(SQLModel):
    nombre: str = Field(min_length=1)
    descripcion: Optional[str] = None
    estado: str = Field(default="Pendiente")
    porcentaje_avance: float = Field(default=0.0, ge=0, le=100)
    fecha_inicio: date
    fecha_final: date
    usuario_id: int = Field(foreign_key="usuario.id")

class Tarea(TareaBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    usuario: Optional[Usuario] = Relationship(back_populates="tareas")
    actividades: List["Actividad"] = Relationship(back_populates="tarea")

class ActividadBase(SQLModel):
    nombre: str = Field(min_length=1)
    descripcion: Optional[str] = None
    estado: str = Field(default="Pendiente")
    fecha: date
    completada: bool = Field(default=False)
    tarea_id: int = Field(foreign_key="tarea.id")

class Actividad(ActividadBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    tarea: Optional[Tarea] = Relationship(back_populates="actividades")

# --- ESQUEMAS DE RESPUESTA ---
class TareaResponse(TareaBase):
    id: int

class UsuarioConTareasResponse(UsuarioBase):
    id: int
    tareas: List[TareaResponse] = []