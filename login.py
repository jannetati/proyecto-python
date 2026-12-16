# login.py - Módulo de Autenticación
def validar_credenciales(usuario, password):
    if usuario == "admin" and password == "secret123":
        return True, "Acceso concedido como Administrador"
    elif usuario == "dev" and password == "python2026":
        return True, "Acceso concedido como Desarrollador"
    return False, "Credenciales incorrectas"

def solicitar_login():
    user = input("Usuario: ")
    pwd = input("Contraseña: ")
    exito, mensaje = validar_credenciales(user, pwd)
    print(f"Resultado: {mensaje}")
    return exito
