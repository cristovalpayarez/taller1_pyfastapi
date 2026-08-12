# Se importan las clases necesarias de FastAPI:
# - FastAPI: permite crear la aplicación web.
# - HTTPException: permite devolver errores HTTP personalizados.
from fastapi import FastAPI, HTTPException

# Se importa la función que consume la API de Rick & Morty.
# Esta función obtiene un personaje aleatorio o uno específico según el ID recibido.
from services.rick_morty_api import get_random_character
from models import trainee_model
from views import trainee_view


# Se crea una instancia de la aplicación FastAPI.
# La información proporcionada aparecerá en la documentación automática (/docs).
app = FastAPI(
    title="Rick and Morty Consumer API",
    description="API simple con FastAPI para consumir la API de Rick & Morty",
    version="1.0.0"
)
# Se crean los endpoints necesarios

# Endpoint raíz de la API.
# Se accede escribiendo: http://localhost:8000/
@app.get("/")
def home():
    # Devuelve un mensaje de bienvenida en formato JSON.
    return {
        "message": "Bienvenido a la API de Rick & Morty con FastAPI. Visita /docs para ver la documentación interactiva."
    }


# Endpoint que obtiene un personaje aleatorio.
# URL: http://localhost:8000/character/random
@app.get("/character/random")
async def read_random_character():
    """
    Endpoint para obtener un personaje completamente aleatorio.
    """

    # Llama a la función asíncrona que consulta la API externa.
    # Como la función es async, se utiliza await para esperar el resultado.
    character = await get_random_character()

    # Si la función devuelve None o un valor vacío,
    # significa que hubo un problema al consultar la API.
    if not character:
        raise HTTPException(
            status_code=500,
            detail="No se pudo obtener el personaje de la API externa."
        )

    # Devuelve el personaje en formato JSON.
    return character


# Endpoint para buscar un personaje por su ID.
# Ejemplo:
# http://localhost:8000/character/25
@app.get("/character/{character_id}")
async def read_character_by_id(character_id: int):
    """
    Endpoint para obtener un personaje específico mediante su ID.
    """

    # Se valida que el ID esté dentro del rango existente
    # en la API de Rick & Morty.
    if character_id < 1 or character_id > 826:
        raise HTTPException(
            status_code=400,
            detail="El ID del personaje debe estar entre 1 y 826."
        )

    # Se llama a la función enviando el ID recibido.
    # La función buscará ese personaje específico.
    character = await get_random_character(character_id=character_id)

    # Si no existe un personaje con ese ID,
    # se devuelve un error 404 (No encontrado).
    if not character:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontró el personaje con ID {character_id}."
        )

    # Si todo salió bien, devuelve la información del personaje.
    return character

# Cargar los aprendices desde el archivo JSON al iniciar FastAPI
@app.on_event("startup")
def load_trainees():
    """
    Carga los aprendices desde el archivo JSON
    al iniciar la aplicación.
    """
    trainee_model._load_trainees()


# ============================================================
# OBTENER TODOS LOS APRENDICES
# ============================================================
 
@app.get("/trainees", tags=["trainees"])
def get_all_trainees():
    """
    Endpoint para obtener todos los aprendices registrados.
    """
    return trainee_model.get_all()

def main(): 
    trainee_view.main_menu_controller()
if __name__ == "__main__":
    main()