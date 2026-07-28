from views import trainee_view
from templates import trainee_template

def main():
    while True:
        #registrar un aprendiz
        trainee_view.registrar_traine_view()

        trainee_view.status_view()

        if not trainee_template.display_confirm_next():
            print("Saliendo del programa...")
            break

if __name__ == "__main__":
    main()