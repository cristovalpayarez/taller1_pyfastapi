import json
import csv
import os

# --- Requerimiento 1: Refactorizar ruta del archivo JSON en la carpeta data/ ---
# BASE_DIR = .../src/models  -> subimos 2 niveles para llegar a la raíz del proyecto
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.normpath(os.path.join(BASE_DIR, "..", "..", "data"))
JSON_FILE = os.path.join(DATA_DIR, "aprendices.json")

# Aseguramos que la carpeta data/ exista, sin importar desde dónde se ejecute el programa
os.makedirs(DATA_DIR, exist_ok=True)


def _load_trainees():
    """Carga los aprendices desde el archivo JSON. Si no existe o está corrupto, retorna []"""
    if not os.path.exists(JSON_FILE):
        return []
    try:
        with open(JSON_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def _save_trainees():
    """Persiste la lista actual de aprendices en el archivo JSON"""
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(trainee, f, indent=4, ensure_ascii=False)


# Se carga la lista al iniciar el módulo
trainee = _load_trainees()


def get_all():
    return trainee


def search_by_documento(documento):
    for a in trainee:
        if a["documento"] == documento:
            return a
    return None  # Corregido: antes el return None estaba dentro del for (bug original)


def search_by_nombre(nombre):
    """Requerimiento 5: búsqueda por nombre (coincidencia parcial, sin distinguir mayúsculas)"""
    nombre = nombre.strip().lower()
    return [a for a in trainee if nombre in a["nombre"].lower()]


def search_by_ficha(ficha):
    """Requerimiento 5: búsqueda por ficha"""
    ficha = ficha.strip()
    return [a for a in trainee if a["ficha"] == ficha]


def register_trainee(new_trainee):
    if search_by_documento(new_trainee["documento"]) is not None:
        return False

    trainee.append(new_trainee)
    _save_trainees()
    return True


def update_trainee(documento, datos_actualizados):
    """Requerimiento 3: editar un aprendiz existente"""
    aprendiz = search_by_documento(documento)
    if aprendiz is None:
        return False

    aprendiz.update(datos_actualizados)
    _save_trainees()
    return True


def delete_trainee(documento):
    """Requerimiento 4: eliminar un aprendiz existente"""
    aprendiz = search_by_documento(documento)
    if aprendiz is None:
        return False

    trainee.remove(aprendiz)
    _save_trainees()
    return True


def export_to_csv(filename="aprendices"):
    """Requerimiento 6: exportar la lista de aprendices a un archivo CSV en data/"""
    ruta = os.path.join(DATA_DIR, f"{filename}.csv")
    campos = ["tipo", "documento", "nombre", "ficha", "programa", "correo"]

    with open(ruta, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=campos)
        writer.writeheader()
        for a in trainee:
            writer.writerow({campo: a.get(campo, "") for campo in campos})

    return ruta