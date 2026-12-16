# auth.py - Módulo de Permisos y Autorización
ROLES_PERMISOS = {
    "admin": ["crear", "leer", "actualizar", "eliminar"],
    "dev": ["leer", "actualizar"],
    "guest": ["leer"]
}

def verificar_permiso(rol, accion):
    permisos = ROLES_PERMISOS.get(rol, [])
    if accion in permisos:
        return True
    return False
