from fastapi import FastAPI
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






