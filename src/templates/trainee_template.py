import re

EMAIL_REGEX = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9.-]+$'
TIPOS_DOC_VALIDOS = {"CC", "TI", "CE"}


# ---------- Validadores ----------

def _es_alfabetico(valor):
    return bool(valor) and all(c.isalpha() or c.isspace() for c in valor)


def _es_numerico(valor):
    return valor.isdigit()


def _es_tipo_doc(valor):
    return valor.upper() in TIPOS_DOC_VALIDOS


def _es_email(valor):
    return re.match(EMAIL_REGEX, valor) is not None


# ---------- Helpers de entrada ----------

def _pedir_dato(mensaje, validador, error_msg):
    """Pide un dato por consola hasta que sea válido según 'validador'."""
    while True:
        valor = input(mensaje).strip()
        if validador(valor):
            return valor
        print(f"⚠️  {error_msg}")


def _pedir_dato_opcional(mensaje, validador, valor_actual, error_msg):
    """Como _pedir_dato, pero si el usuario deja vacío conserva 'valor_actual'."""
    while True:
        valor = input(mensaje).strip()
        if valor == "":
            return valor_actual
        if validador(valor):
            return valor
        print(f"⚠️  {error_msg}")


# ---------- Entrada de datos: registro ----------

def get_trainee_input():
    """Solicita al usuario los datos de un nuevo aprendiz, validando cada campo."""
    tipo_doc = _pedir_dato(
        "Ingrese el tipo de documento (CC/TI/CE): ",
        _es_tipo_doc,
        "Debe ser CC, TI o CE."
    ).upper()

    documento = _pedir_dato(
        "Ingrese el número de documento: ",
        _es_numerico,
        "El documento solo puede contener números."
    )

    nombre = _pedir_dato(
        "Ingrese el nombre del aprendiz: ",
        _es_alfabetico,
        "El nombre solo puede contener letras y espacios."
    )

    ficha = _pedir_dato(
        "Ingrese el número de la ficha: ",
        _es_numerico,
        "La ficha solo puede contener números."
    )

    programa = _pedir_dato(
        "Ingrese el nombre del programa: ",
        _es_alfabetico,
        "El programa solo puede contener letras y espacios."
    )

    email = _pedir_dato(
        "Ingrese el correo electrónico: ",
        _es_email,
        "Correo inválido. Ejemplo: nombre@dominio.com"
    )

    return {
        "tipo_doc": tipo_doc,
        "documento": documento,
        "nombre": nombre,
        "ficha": ficha,
        "programa": programa,
        "email": email,
    }


# ---------- Entrada de datos: edición ----------

def get_updated_trainee_input(current):
    """Solicita nuevos datos para editar un aprendiz existente.
    Si el usuario deja un campo vacío, se conserva el valor actual.
    El documento no se puede modificar (es el identificador del registro).
    """
    print("\n(Deja vacío y presiona Enter para mantener el valor actual)")

    tipo_doc = _pedir_dato_opcional(
        f"Tipo de documento [{current['tipo_doc']}]: ",
        _es_tipo_doc, current["tipo_doc"],
        "Debe ser CC, TI o CE."
    ).upper()

    nombre = _pedir_dato_opcional(
        f"Nombre [{current['nombre']}]: ",
        _es_alfabetico, current["nombre"],
        "El nombre solo puede contener letras y espacios."
    )

    ficha = _pedir_dato_opcional(
        f"Ficha [{current['ficha']}]: ",
        _es_numerico, current["ficha"],
        "La ficha solo puede contener números."
    )

    programa = _pedir_dato_opcional(
        f"Programa [{current['programa']}]: ",
        _es_alfabetico, current["programa"],
        "El programa solo puede contener letras y espacios."
    )

    email = _pedir_dato_opcional(
        f"Correo [{current['email']}]: ",
        _es_email, current["email"],
        "Correo inválido. Ejemplo: nombre@dominio.com"
    )

    return {
        "tipo_doc": tipo_doc,
        "documento": current["documento"],
        "nombre": nombre,
        "ficha": ficha,
        "programa": programa,
        "email": email,
    }


# ---------- Entrada de datos: buscar / editar / eliminar por documento ----------

def get_document_input(mensaje="Ingrese el número de documento: "):
    return _pedir_dato(mensaje, _es_numerico, "El documento solo puede contener números.")


def get_search_criteria():
    """Pregunta si se busca por nombre o por ficha, y pide el valor."""
    while True:
        criterio = input("Buscar por (1) Nombre o (2) Ficha: ").strip()
        if criterio in ("1", "2"):
            break
        print("⚠️  Opción inválida, ingrese 1 o 2.")

    if criterio == "1":
        valor = _pedir_dato(
            "Ingrese el nombre o parte del nombre a buscar: ",
            _es_alfabetico,
            "Solo se permiten letras y espacios."
        )
        return "nombre", valor

    valor = _pedir_dato(
        "Ingrese el número de ficha: ",
        _es_numerico,
        "La ficha solo puede contener números."
    )
    return "ficha", valor


def get_export_filename(default="aprendices_export.csv"):
    valor = input(f"Nombre del archivo CSV [{default}]: ").strip()
    return valor if valor else default


def confirm_action(mensaje="¿Está seguro? (s/n): "):
    return input(mensaje).strip().lower() in ("s", "si", "sí")


# ---------- Salida de datos ----------

def display_message(message):
    icons = {"success": "✅ ", "error": "⚠️ ", "info": "ℹ️ "}
    print(f"{icons.get(message['type'], '')} {message['text']}")


def display_trainees_list(trainees, title="Lista de aprendices"):
    """Muestra el listado de aprendices en consola con un título."""
    print(f"\n{title}")
    if not trainees:
        print("No hay aprendices registrados.")
        return

    for t in trainees:
        print(
            f"- {t.get('tipo_doc', '')} {t.get('documento')}: "
            f"{t.get('nombre')} (Ficha: {t.get('ficha')}, Programa: {t.get('programa')}, "
            f"Email: {t.get('email', '')})"
        )