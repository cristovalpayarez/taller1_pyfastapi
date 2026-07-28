from models import trainee_model
from templates import trainee_template

def registrar_traine_view():
    data = trainee_template.request_data()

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

def status_view():
    all_trainees = trainee_model.get_all()
    trainee_template.display_trainees(all_trainees)
    
        