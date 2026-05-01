from security_models import bell_lapadula, biba

def simulate_access(user, file, action, model):
    if model == "BLP":
        can_access = bell_lapadula.can_read(user, file) if action == "read" else bell_lapadula.can_write(user, file)
    elif model == "Biba":
        can_access = biba.can_read(user, file) if action == "read" else biba.can_write(user, file)
    else:
        can_access = False

    print(f"{user.username} intentando {action} '{file.name}' bajo modelo {model} → {'✅ PERMITIDO' if can_access else '❌ DENEGADO'}")
