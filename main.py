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






