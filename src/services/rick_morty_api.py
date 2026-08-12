import httpx
import random

API_URL = "https://rickandmortyapi.com/api/character"

async def get_random_character(character_id: int = None):
    """Obtiene un personaje aleatorio de la API de Rick and Morty."""
    if character_id is None:
        random_id = random.randint(1, 826)  # Hay 826 personajes en la API
    else:
        random_id = character_id

    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{API_URL}/{random_id}", timeout=5.0)
            if response.status_code == 200:
                data = response.json()
                return {
                    "id": data.get("id"),
                    "name": data.get("name"),
                    "species": data.get("species"),
                    "status": data.get("status"),
                    "image": data.get("image")
                }
    except Exception:
        pass
    
    return None