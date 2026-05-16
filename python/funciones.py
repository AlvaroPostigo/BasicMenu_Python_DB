from conexion_db import connect_to_database

def mostrar_usuarios():
        
        connection, cursor = connect_to_database()

        query = "SELECT * FROM usuarios" #variable para seleccionar los registos de la tabla

        cursor.execute(query)

        records = cursor.fetchall() # los registros se almacenan en la variable records

        if records:
            print("Registros en la tabla 'usuarios':")
            for record in records:
                print(f"DNI: {record[0]}, Nombre: {record[1]}, Edad: {record[2]}")
        else:
            print("No hay registros en la tabla 'usuarios'.")


def insertar_usuario():

    connection, cursor = connect_to_database()

    dni = input("Ingrese su DNI: ")
    nombre = input("Ingrese su Nombre: ")
    edad = int(input("Ingrese su Edad: "))

    query = f"INSERT INTO usuarios (dni, nombre, edad) VALUES ('{dni}', '{nombre}', {edad})"

    # Ejecutamos la consulta de insercion 
    cursor.execute(query)
    connection.commit()
    print("Nuevo usuario insertado correctamente.")

def actualizar_usuario():

    connection, cursor = connect_to_database()

    dni_actualizar = input("Ingrese el DNI del usuario que desea actualizar: ")

    query_select = f"SELECT * FROM usuarios WHERE dni = '{dni_actualizar}'"

    cursor.execute(query_select)

    record = cursor.fetchone()
    if record:
        # Mostrar información del registro antes de la actualización
        print(f"Registro encontrado: DNI: {record[0]}, Nombre: {record[1]}, Edad: {record[2]}")

        nuevo_nombre = input("Ingrese el nuevo Nombre: ")
        nueva_edad = int(input("Ingrese la nueva Edad: "))

        query_update = f"UPDATE usuarios SET nombre = '{nuevo_nombre}', edad = {nueva_edad} WHERE dni = '{dni_actualizar}'"

        # Ejecutamos la consulta de actualización
        cursor.execute(query_update)
        connection.commit()
        print("Usuario actualizado correctamente.")
        mostrar_usuarios()
    else : 
         print ('No existe el usuario')

def borrar_usuario():

    connection, cursor = connect_to_database()

    dni_borrar = input("Ingrese el DNI del usuario que desea borrar: ")

    query_delete = f"DELETE FROM usuarios WHERE dni = '{dni_borrar}'"

    # Ejecutamos la consulta de borrado
    cursor.execute(query_delete)
    connection.commit()
    print("Usuario borrado correctamente.")
    mostrar_usuarios()

    
