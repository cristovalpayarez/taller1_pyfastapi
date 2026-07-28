trainee = []

def get_all():
    return trainee

def search_by_documento(documento):
    for a in trainee:
        if a["documento"] == documento:
            return a
        return None

def register_trainee(new_trainee):
    if search_by_documento(new_trainee["documento"]) is not None:
        return False 

    trainee.append(new_trainee)
    return True