from typing import List
from fastapi import FastAPI, HTTPException, status
from models import (
    UsuarioCreate, UsuarioResponse, UsuarioConTareasResponse,
    TareaCreate, TareaResponse,
    ActividadCreate, ActividadResponse
)

app = FastAPI(title="API Gestión de Tareas - Persistencia en Memoria")

# BBDD Simulada en Memoria
db_usuarios = []
db_tareas = []
db_actividades = []

# Autoincrementadores para los IDs
id_usuario_seq = 1
id_tarea_seq = 1
id_actividad_seq = 1


# ==========================================
# ENDPOINTS DE USUARIOS
# ==========================================

@app.post("/usuarios/", response_model=UsuarioResponse, status_code=status.HTTP_201_CREATED)
def crear_usuario(usuario: UsuarioCreate):
    global id_usuario_seq
    # Validar que el correo sea único en la lista en memoria
    if any(u["correo"] == usuario.correo for u in db_usuarios):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El correo electrónico ya está registrado."
        )
    
    nuevo_usuario = usuario.model_dump()
    nuevo_usuario["id"] = id_usuario_seq
    id_usuario_seq += 1
    
    db_usuarios.append(nuevo_usuario)
    return nuevo_usuario


@app.get("/usuarios/", response_model=List[UsuarioConTareasResponse])
def listar_usuarios():
    # Retorna la lista de usuarios incluyendo sus tareas asociadas
    resultado = []
    for usr in db_usuarios:
        tareas_asociadas = [t for t in db_tareas if t["usuario_id"] == usr["id"]]
        usr_dict = dict(usr)
        usr_dict["tareas"] = tareas_asociadas
        resultado.append(usr_dict)
    return resultado


# ==========================================
# ENDPOINTS DE TAREAS
# ==========================================

@app.post("/tareas/", response_model=TareaResponse, status_code=status.HTTP_201_CREATED)
def crear_tarea(tarea: TareaCreate):
    global id_tarea_seq
    # Validar que el usuario_id provisto exista
    usuario_existe = any(u["id"] == tarea.usuario_id for u in db_usuarios)
    if not usuario_existe:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No se encontró un usuario con el ID {tarea.usuario_id}."
        )
    
    nueva_tarea = tarea.model_dump()
    nueva_tarea["id"] = id_tarea_seq
    id_tarea_seq += 1
    
    db_tareas.append(nueva_tarea)
    return nueva_tarea


@app.get("/tareas/", response_model=List[TareaResponse])
def listar_tareas():
    return db_tareas


# ==========================================
# ENDPOINTS DE ACTIVIDADES
# ==========================================

@app.post("/tareas/{tarea_id}/actividades/", response_model=ActividadResponse, status_code=status.HTTP_201_CREATED)
def crear_actividad_para_tarea(tarea_id: int, actividad: ActividadCreate):
    global id_actividad_seq
    # Validar que la tarea_id exista
    tarea_existe = any(t["id"] == tarea_id for t in db_tareas)
    if not tarea_existe:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No se encontró una tarea con el ID {tarea_id}."
        )
    
    nueva_actividad = actividad.model_dump()
    nueva_actividad["id"] = id_actividad_seq
    nueva_actividad["tarea_id"] = tarea_id
    id_actividad_seq += 1
    
    db_actividades.append(nueva_actividad)
    return nueva_actividad


@app.patch("/actividades/{actividad_id}", response_model=ActividadResponse)
def conmutar_estado_actividad(actividad_id: int):
    actividad = next((a for a in db_actividades if a["id"] == actividad_id), None)
    if not actividad:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No se encontró la actividad con ID {actividad_id}."
        )
    
    # Invertir el valor booleano del campo completada
    actividad["completada"] = not actividad["completada"]
    return actividad