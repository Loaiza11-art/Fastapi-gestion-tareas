from fastapi import FastAPI, HTTPException, status
from typing import List

import baseDeDatos as db
import models

app = FastAPI


# ==========================================
# ENDPOINTS DE USUARIOS
# ==========================================

@app.get("/usuarios/", response_model=List[models.UsuarioResponse])
def listar_usuarios():
    return db.db_usuarios

@app.post("/usuarios/", response_model=models.UsuarioResponse, status_code=status.HTTP_201_CREATED)
def crear_usuario(usuario: models.UsuarioCreate):
    nuevo_usuario = {
        "id": db.id_usuario_counter,
        "nombre": usuario.nombre,
        "email": usuario.email
    }
    db.db_usuarios.append(nuevo_usuario)
    db.id_usuario_counter += 1
    return nuevo_usuario

# ==========================================
# ENDPOINTS DE TAREAS
# ==========================================

@app.post("/tareas/", response_model=models.TareaResponse, status_code=status.HTTP_201_CREATED)
def crear_tarea(tarea: models.TareaCreate):
    # Validar que el usuario exista
    usuario_existe = any(u["id"] == tarea.usuario_id for u in db.db_usuarios)
    if not usuario_existe:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"El usuario con id {tarea.usuario_id} no existe."
        )

    nueva_tarea = {
        "id": db.id_tarea_counter,
        "titulo": tarea.titulo,
        "descripcion": tarea.descripcion,
        "usuario_id": tarea.usuario_id
    }
    db.db_tareas.append(nueva_tarea)
    db.id_tarea_counter += 1
    return nueva_tarea

@app.get("/tareas/", response_model=List[models.TareaResponse])
def listar_tareas():
    return db.db_tareas

# ==========================================
# ENDPOINTS DE ACTIVIDADES
# ==========================================

@app.post("/tareas/{tarea_id}/actividades/", response_model=models.ActividadResponse, status_code=status.HTTP_201_CREATED)
def crear_actividad(tarea_id: int, actividad: models.ActividadCreate):
    # Validar que la tarea exista
    tarea_existe = any(t["id"] == tarea_id for t in db.db_tareas)
    if not tarea_existe:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"La tarea con id {tarea_id} no existe."
        )

    nueva_actividad = {
        "id": db.id_actividad_counter,
        "tarea_id": tarea_id,
        "descripcion": actividad.descripcion,
        "completada": False  # Inicia por defecto en False
    }
    db.db_actividades.append(nueva_actividad)
    db.id_actividad_counter += 1
    return nueva_actividad

@app.patch("/actividades/{actividad_id}", response_model=models.ActividadResponse)
def cambiar_estado_actividad(actividad_id: int, estado: models.ActividadStatusUpdate):
    # Buscar la actividad
    for act in db.db_actividades:
        if act["id"] == actividad_id:
            act["completada"] = estado.completada
            return act

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, 
        detail=f"La actividad con id {actividad_id} no existe."
    )









