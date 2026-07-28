def request_data():
    tipo = input("Ingrese el tipo de documento: ")
    documento = input("Ingrese el número de documento: ")
    nombre = input("Ingrese el nombre del aprendiz: ")
    ficha = input("Ingrese el número de la ficha: ")
    programa = input("Ingrese el nombre del programa: ")
    return {
        "tipo": tipo,
        "documento": documento,
        "nombre": nombre,
        "ficha": ficha,
        "programa": programa
    }

def display_message(message):
    icons = {
        "success": "[✔]",
        "error": "[✖]",
        "info": "[ℹ]"
    }
    print(f"{icons.get(message['type'], '[?]')} {message['text']}")

def display_trainees(trainees):
    if not trainees:
        print("No hay aprendices registrados.")
        return

    print("Lista de aprendices registrados:")
    for t in trainees:
        print(f"-{t.get('tipo_documento')} {t.get('documento')}: {t.get('nombre')} (Ficha: {t.get('ficha')}, Programa: {t.get('programa')})")


def display_confirm_next():
    opcion = input("¿Desea registrar otro aprendiz? (s/n): ")
    return opcion == 's' or opcion == 'si'
