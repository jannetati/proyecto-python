# main.py - Punto de entrada del sistema
import login
import auth

print("=== SEMAFA - Sistema de Gestión de Software ===")
print("Versión 1.2 - Con Login y Autenticación de Permisos")

def mostrar_menu():
    print("1. Iniciar Sesión")
    if login.solicitar_login():
        rol = input("Rol para demostración de permisos: ")
        accion = input("Acción: ")
        print("Permiso:", auth.verificar_permiso(rol, accion))
    print("2. Registrar Usuario")
    print("3. Salir")

if __name__ == "__main__":
    mostrar_menu()
