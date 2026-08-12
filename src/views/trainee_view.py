from models import trainee_model
from templates import trainee_template


def register_view():
    """Controlador para registrar un nuevo aprendiz."""
    data = trainee_template.get_trainee_input()

    if trainee_model.search_by_document(data["documento"]):
        trainee_template.display_message({
            "type": "error",
            "text": "El documento ya está registrado."
        })
        return

    trainee_model.register_trainee(data)
    trainee_template.display_message({
        "type": "success",
        "text": f"Aprendiz {data['nombre']} registrado."
    })


def list_view():
    """Controlador para listar todos los aprendices registrados."""
    all_trainees = trainee_model.get_all()
    trainee_template.display_trainees_list(
        all_trainees,
        "Todos los Aprendices Registrados"
    )


def edit_view():
    """Controlador para editar los datos de un aprendiz existente."""
    documento = trainee_template.get_document_input(
        "Ingrese el documento del aprendiz a editar: "
    )
    current = trainee_model.search_by_document(documento)

    if not current:
        trainee_template.display_message({
            "type": "error",
            "text": f"No se encontró ningún aprendiz con el documento {documento}."
        })
        return

    updated_data = trainee_template.get_updated_trainee_input(current)
    trainee_model.update_trainee(documento, updated_data)
    trainee_template.display_message({
        "type": "success",
        "text": f"Aprendiz {updated_data['nombre']} actualizado correctamente."
    })


def delete_view():
    """Controlador para eliminar un aprendiz existente, con confirmación."""
    documento = trainee_template.get_document_input(
        "Ingrese el documento del aprendiz a eliminar: "
    )
    current = trainee_model.search_by_document(documento)

    if not current:
        trainee_template.display_message({
            "type": "error",
            "text": f"No se encontró ningún aprendiz con el documento {documento}."
        })
        return

    if not trainee_template.confirm_action(
        f"¿Seguro que desea eliminar a {current['nombre']}? (s/n): "
    ):
        trainee_template.display_message({
            "type": "info",
            "text": "Eliminación cancelada."
        })
        return

    trainee_model.delete_trainee(documento)
    trainee_template.display_message({
        "type": "success",
        "text": f"Aprendiz {current['nombre']} eliminado correctamente."
    })


def search_view():
    """Controlador para buscar aprendices por nombre o por ficha."""
    criterio, valor = trainee_template.get_search_criteria()

    if criterio == "nombre":
        resultados = trainee_model.search_by_name(valor)
    else:
        resultados = trainee_model.search_by_ficha(valor)

    trainee_template.display_trainees_list(
        resultados,
        f"Resultados de búsqueda por {criterio} = '{valor}'"
    )


def export_view():
    """Controlador para exportar la lista de aprendices a un archivo CSV."""
    filename = trainee_template.get_export_filename()
    ruta = trainee_model.export_to_csv(filename)

    if ruta is None:
        trainee_template.display_message({
            "type": "error",
            "text": "No hay aprendices registrados para exportar."
        })
        return

    trainee_template.display_message({
        "type": "success",
        "text": f"Lista exportada correctamente en: {ruta}"
    })


def main_menu_controller():
    """Bucle principal del menú de consola. Pide una opción al usuario
    y ejecuta el controlador correspondiente hasta que elija salir.
    """
    opciones = {
        "1": register_view,
        "2": list_view,
        "3": edit_view,
        "4": delete_view,
        "5": search_view,
        "6": export_view,
    }

    while True:
        print("\n===== SISTEMA DE GESTIÓN DE APRENDICES SENA =====")
        print("1. Registrar nuevo aprendiz")
        print("2. Listar todos los aprendices")
        print("3. Editar aprendiz")
        print("4. Eliminar aprendiz")
        print("5. Buscar aprendiz (por nombre o ficha)")
        print("6. Exportar lista a CSV")
        print("7. Salir")

        opcion = input("Seleccione una opción (1-7): ").strip()

        if opcion == "7":
            print("¡Hasta luego!")
            break

        accion = opciones.get(opcion)
        if accion is None:
            trainee_template.display_message({
                "type": "error",
                "text": "Opción inválida, intente de nuevo."
            })
            continue

        accion()