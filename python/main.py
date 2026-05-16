from conexion_db import connect_to_database
from funciones import *

def show_menu():
    menu = """
    MENU
    1) Mostrar los registros de la tabla
    2) Insertar un nuevo registro en la tabla
    3) Actualizar un registro de la tabla
    4) Borrar un registro de la tabla
    5) Salir
    ** 
    """
    print(menu)

def run_menu():
    # Conectamos a la base de datos
    connection, cursor = connect_to_database()

    #Se ejecuta el ciclo infinito while-true 
    while True:
        show_menu()
        try:
            opcion = int(input("Elija una opción: "))

            if opcion == 1:
                mostrar_usuarios()

            elif opcion == 2:
                insertar_usuario()

            elif opcion == 3:
                actualizar_usuario()

            elif opcion == 4:
                borrar_usuario()

            elif opcion == 5:
                print("Saliendo...")
                break

            else:
                print("Opción inválida. Intente nuevamente.")

        except ValueError:
            print("Ingrese un número válido.")

    cursor.close()
    connection.close()
    print("Conexión cerrada")

run_menu()