import mysql.connector #el módulo mysql.connector, es una biblioteca que permite la conexión y comunicación entre un script de Python y una base de datos MySQL

def connect_to_database():
        # Establecer conexión
        connection = mysql.connector.connect(
            host='localhost',  
            database='PostigoUTP',  
            user='root',  
            password='Aleal_180620!' 
        )

        if connection.is_connected():

            cursor = connection.cursor() #creamos un objeto de tipo 'cursor'. Este nos permitira interactuar con la base de datos 

            # Devuelve el cursor y la conexión para que puedan ser usados externamente
            return connection, cursor


