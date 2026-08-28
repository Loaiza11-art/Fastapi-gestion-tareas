import os
from sqlmodel import create_engine, Session
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Crear el motor de la base de datos
engine = create_engine(DATABASE_URL, echo=True)

# Dependencia para obtener la sesión en cada endpoint
def get_session():
    with Session(engine) as session:
        yield session