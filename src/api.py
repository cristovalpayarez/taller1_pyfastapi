# Se importan las clases necesarias de FastAPI:
# - FastAPI: permite crear la aplicación web.
# - HTTPException: permite devolver errores HTTP personalizados.
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

# Se importa la función que consume la API de Rick & Morty.
from services.rick_morty_api import get_random_character

# Se importa el modelo de aprendices (persistencia en data/aprendices.json).
from models import trainee_model

# Se importan los esquemas Pydantic para validar la entrada de datos.
from schema.trainee_schema import TraineeCreate, TraineeUpdate


# Se crea una instancia de la aplicación FastAPI.
app = FastAPI(
    title="Rick and Morty + Gestión de Aprendices API",
    description="API con FastAPI para consumir Rick & Morty y gestionar aprendices SENA",
    version="1.0.0"
)


# ============================================================
# Endpoints Rick & Morty (ya existentes)
# ============================================================

@app.get("/")
def home():
    return {
        "message": "Bienvenido a la API de Rick & Morty y Gestión de Aprendices. Visita /docs."
    }


@app.get("/character/random")
async def read_random_character():
    """Endpoint para obtener un personaje completamente aleatorio."""
    character = await get_random_character()
    if not character:
        raise HTTPException(
            status_code=500,
            detail="No se pudo obtener el personaje de la API externa."
        )
    return character


@app.get("/character/{character_id}")
async def read_character_by_id(character_id: int):
    """Endpoint para obtener un personaje específico mediante su ID."""
    if character_id < 1 or character_id > 826:
        raise HTTPException(
            status_code=400,
            detail="El ID del personaje debe estar entre 1 y 826."
        )
    character = await get_random_character(character_id=character_id)
    if not character:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontró el personaje con ID {character_id}."
        )
    return character


# ============================================================
# Endpoints Gestión de Aprendices (7 endpoints)
# ============================================================
# IMPORTANTE: las rutas fijas (/aprendices/buscar, /aprendices/exportar)
# van declaradas ANTES que la ruta dinámica /aprendices/{documento},
# porque FastAPI resuelve las rutas en el orden en que se declaran.

# 1) Registrar un nuevo aprendiz
@app.post("/aprendices", status_code=201)
def crear_aprendiz(aprendiz: TraineeCreate):
    data = aprendiz.model_dump()

    if trainee_model.search_by_document(data["documento"]):
        raise HTTPException(
            status_code=409,
            detail="El documento ya está registrado."
        )

    trainee_model.register_trainee(data)
    return data


# 2) Listar todos los aprendices
@app.get("/aprendices")
def listar_aprendices():
    return trainee_model.get_all()


# 3) Buscar aprendices por nombre o por ficha
@app.get("/aprendices/buscar")
def buscar_aprendices(nombre: Optional[str] = None, ficha: Optional[str] = None):
    if nombre:
        return trainee_model.search_by_name(nombre)
    if ficha:
        return trainee_model.search_by_ficha(ficha)

    raise HTTPException(
        status_code=400,
        detail="Debe indicar el parámetro 'nombre' o 'ficha' para buscar. "
               "Ejemplo: /aprendices/buscar?nombre=juan"
    )


# 4) Exportar la lista de aprendices a CSV
@app.get("/aprendices/exportar")
def exportar_aprendices():
    ruta = trainee_model.export_to_csv()

    if ruta is None:
        raise HTTPException(
            status_code=404,
            detail="No hay aprendices registrados para exportar."
        )

    return FileResponse(
        path=ruta,
        media_type="text/csv",
        filename="aprendices_export.csv"
    )


# 5) Obtener un aprendiz específico por documento
@app.get("/aprendices/{documento}")
def obtener_aprendiz(documento: str):
    aprendiz = trainee_model.search_by_document(documento)
    if not aprendiz:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontró el aprendiz con documento {documento}."
        )
    return aprendiz


# 6) Editar un aprendiz existente
@app.put("/aprendices/{documento}")
def editar_aprendiz(documento: str, cambios: TraineeUpdate):
    actual = trainee_model.search_by_document(documento)
    if not actual:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontró el aprendiz con documento {documento}."
        )

    datos_actualizados = actual.copy()
    for campo, valor in cambios.model_dump(exclude_unset=True).items():
        datos_actualizados[campo] = valor

    trainee_model.update_trainee(documento, datos_actualizados)
    return datos_actualizados


# 7) Eliminar un aprendiz existente
@app.delete("/aprendices/{documento}")
def eliminar_aprendiz(documento: str):
    eliminado = trainee_model.delete_trainee(documento)
    if not eliminado:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontró el aprendiz con documento {documento}."
        )
    return {"message": f"Aprendiz con documento {documento} eliminado correctamente."}