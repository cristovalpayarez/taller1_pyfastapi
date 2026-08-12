import csv
import json
from pathlib import Path

# Ruta absoluta hacia data/aprendices.json, calculada a partir de la ubicación
# de este archivo (src/models/trainee_model.py -> ../../data/aprendices.json).
# Así funciona sin importar desde qué carpeta se ejecute el programa.
DATA_FILE = Path(__file__).resolve().parent.parent.parent / "data" / "aprendices.json"


def _load_trainees():
    """Lee la lista de aprendices desde el archivo JSON.
    Si el archivo no existe o está corrupto/vacío, devuelve una lista vacía.
    """
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def _save_trainees(trainees):
    """Escribe la lista de aprendices en el archivo JSON.
    Crea la carpeta data/ si todavía no existe.
    """
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(trainees, f, indent=4, ensure_ascii=False)


def get_all():
    return _load_trainees()


def search_by_document(documento):
    """Busca un aprendiz por su número de documento (coincidencia exacta).
    Devuelve el aprendiz si existe, o None si no se encuentra.
    """
    trainees = _load_trainees()
    for t in trainees:
        if t["documento"] == documento:
            return t
    return None


def search_by_name(nombre):
    """Busca aprendices cuyo nombre contenga el texto dado (sin distinguir mayúsculas)."""
    trainees = _load_trainees()
    nombre_lower = nombre.lower()
    return [t for t in trainees if nombre_lower in t.get("nombre", "").lower()]


def search_by_ficha(ficha):
    """Busca aprendices que pertenezcan a una ficha específica."""
    trainees = _load_trainees()
    return [t for t in trainees if t.get("ficha") == ficha]


def register_trainee(new_trainee):
    """Registra un nuevo aprendiz si su documento no existe todavía."""
    trainees = _load_trainees()

    for t in trainees:
        if t["documento"] == new_trainee["documento"]:
            return False

    trainees.append(new_trainee)
    _save_trainees(trainees)
    return True


def update_trainee(documento, updated_data):
    """Actualiza los datos de un aprendiz existente, identificado por su documento.
    Devuelve True si se actualizó, False si no se encontró el documento.
    """
    trainees = _load_trainees()

    for i, t in enumerate(trainees):
        if t["documento"] == documento:
            trainees[i] = updated_data
            _save_trainees(trainees)
            return True

    return False


def delete_trainee(documento):
    """Elimina un aprendiz por su documento.
    Devuelve True si se eliminó, False si no existía.
    """
    trainees = _load_trainees()
    filtered = [t for t in trainees if t["documento"] != documento]

    if len(filtered) == len(trainees):
        return False

    _save_trainees(filtered)
    return True


def export_to_csv(filename="aprendices_export.csv"):
    """Exporta todos los aprendices a un archivo CSV dentro de la carpeta data/.
    Devuelve la ruta del archivo generado, o None si no hay aprendices que exportar.
    """
    trainees = _load_trainees()
    if not trainees:
        return None

    filepath = DATA_FILE.parent / filename
    fieldnames = ["tipo_doc", "documento", "nombre", "ficha", "programa", "email"]

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for t in trainees:
            writer.writerow({k: t.get(k, "") for k in fieldnames})

    return str(filepath)