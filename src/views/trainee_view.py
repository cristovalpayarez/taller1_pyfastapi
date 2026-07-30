import re
from models import trainee_model
from templates import trainee_template

TIPOS_DOC_VALIDOS = ["CC", "TI", "CE", "PA"]


# ---------- Requerimiento 2: Validaciones robustas ----------

def validar_tipo_doc(valor):
    return valor.strip().upper() in TIPOS_DOC_VALIDOS


def validar_documento(valor):
    return valor.strip().isdigit() and len(valor.strip()) >= 5


def validar_nombre(valor):
    return bool(re.match(r"^[A-Za-zÁÉÍÓÚáéíóúÑñ ]{2,}$", valor.strip()))


def validar_ficha(valor):
    return valor.strip().isdigit()


def validar_correo(valor):
    return bool(re.match(r"^[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}$", valor.strip()))


def solicitar_campo(mensaje, validador, error_msg):
    """Pide un dato por consola y no continúa hasta que sea válido"""
    while True:
        valor = input(mensaje).strip()
        if validador(valor):
            return valor
        trainee_template.display_message({"type": "error", "text": error_msg})


def solicitar_datos_aprendiz():
    tipo = solicitar_campo(
        "Ingrese el tipo de documento (CC, TI, CE, PA): ",
        validar_tipo_doc,
        "Tipo de documento inválido. Use CC, TI, CE o PA."
    )
    documento = solicitar_campo(
        "Ingrese el número de documento: ",
        validar_documento,
        "El documento debe ser numérico y tener al menos 5 dígitos."
    )
    nombre = solicitar_campo(
        "Ingrese el nombre del aprendiz: ",
        validar_nombre,
        "El nombre solo debe contener letras y espacios."
    )
    ficha = solicitar_campo(
        "Ingrese el número de la ficha: ",
        validar_ficha,
        "La ficha debe ser un valor numérico."
    )
    programa = solicitar_campo(
        "Ingrese el nombre del programa: ",
        validar_nombre,
        "El programa solo debe contener letras y espacios."
    )
    correo = solicitar_campo(
        "Ingrese el correo electrónico: ",
        validar_correo,
        "El correo electrónico no tiene un formato válido (ejemplo: usuario@dominio.com)."
    )
    return {
        "tipo": tipo.upper(),
        "documento": documento,
        "nombre": nombre,
        "ficha": ficha,
        "programa": programa,
        "correo": correo
    }


# ---------- Registrar (ya existía, se mantiene el mismo nombre de función) ----------

def registrar_traine_view():
    data = solicitar_datos_aprendiz()

    if trainee_model.search_by_documento(data["documento"]):
        trainee_template.display_message({
            "type": "error",
            "text": f"El aprendiz con documento {data['documento']} ya está registrado."
        })
        return

    trainee_model.register_trainee(data)
    trainee_template.display_message({
        "type": "success",
        "text": f"Aprendiz {data['nombre']} registrado exitosamente en la ficha {data['ficha']}."
    })


# ---------- Requerimiento 3: Editar aprendiz ----------

def editar_aprendiz_view():
    documento = input("Ingrese el número de documento del aprendiz a editar: ").strip()
    aprendiz = trainee_model.search_by_documento(documento)

    if not aprendiz:
        trainee_template.display_message({
            "type": "error",
            "text": f"No se encontró ningún aprendiz con documento {documento}."
        })
        return

    print("Deje el campo vacío para mantener el valor actual.")

    nuevo_nombre = input(f"Nombre actual ({aprendiz['nombre']}): ").strip()
    if nuevo_nombre and not validar_nombre(nuevo_nombre):
        trainee_template.display_message({"type": "error", "text": "Nombre inválido, se mantiene el valor anterior."})
        nuevo_nombre = ""

    nueva_ficha = input(f"Ficha actual ({aprendiz['ficha']}): ").strip()
    if nueva_ficha and not validar_ficha(nueva_ficha):
        trainee_template.display_message({"type": "error", "text": "Ficha inválida, se mantiene el valor anterior."})
        nueva_ficha = ""

    nuevo_programa = input(f"Programa actual ({aprendiz['programa']}): ").strip()
    if nuevo_programa and not validar_nombre(nuevo_programa):
        trainee_template.display_message({"type": "error", "text": "Programa inválido, se mantiene el valor anterior."})
        nuevo_programa = ""

    nuevo_correo = input(f"Correo actual ({aprendiz.get('correo', '')}): ").strip()
    if nuevo_correo and not validar_correo(nuevo_correo):
        trainee_template.display_message({"type": "error", "text": "Correo inválido, se mantiene el valor anterior."})
        nuevo_correo = ""

    datos_actualizados = {
        "nombre": nuevo_nombre or aprendiz["nombre"],
        "ficha": nueva_ficha or aprendiz["ficha"],
        "programa": nuevo_programa or aprendiz["programa"],
        "correo": nuevo_correo or aprendiz.get("correo", "")
    }

    trainee_model.update_trainee(documento, datos_actualizados)
    trainee_template.display_message({
        "type": "success",
        "text": f"Aprendiz con documento {documento} actualizado exitosamente."
    })


# ---------- Requerimiento 4: Eliminar aprendiz ----------

def eliminar_aprendiz_view():
    documento = input("Ingrese el número de documento del aprendiz a eliminar: ").strip()

    if not trainee_model.search_by_documento(documento):
        trainee_template.display_message({
            "type": "error",
            "text": f"No se encontró ningún aprendiz con documento {documento}."
        })
        return

    confirmar = input(f"¿Está seguro de eliminar al aprendiz con documento {documento}? (s/n): ").strip().lower()
    if confirmar not in ("s", "si", "sí"):
        trainee_template.display_message({"type": "info", "text": "Eliminación cancelada."})
        return

    trainee_model.delete_trainee(documento)
    trainee_template.display_message({
        "type": "success",
        "text": f"Aprendiz con documento {documento} eliminado exitosamente."
    })


# ---------- Requerimiento 5: Buscar aprendiz por nombre o ficha ----------

def buscar_aprendiz_view():
    print("Buscar por: 1) Nombre  2) Ficha")
    opcion = input("Seleccione una opción: ").strip()

    if opcion == "1":
        nombre = input("Ingrese el nombre a buscar: ").strip()
        resultados = trainee_model.search_by_nombre(nombre)
    elif opcion == "2":
        ficha = input("Ingrese la ficha a buscar: ").strip()
        resultados = trainee_model.search_by_ficha(ficha)
    else:
        trainee_template.display_message({"type": "error", "text": "Opción inválida."})
        return

    trainee_template.display_trainees(resultados)


def status_view():
    all_trainees = trainee_model.get_all()
    trainee_template.display_trainees(all_trainees)


# ---------- Requerimiento 6: Exportar a CSV ----------

def exportar_view():
    nombre_archivo = input("Ingrese el nombre del archivo CSV (sin extensión) [aprendices]: ").strip()
    nombre_archivo = nombre_archivo or "aprendices"

    ruta = trainee_model.export_to_csv(nombre_archivo)
    trainee_template.display_message({
        "type": "success",
        "text": f"Datos exportados exitosamente a {ruta}"
    })