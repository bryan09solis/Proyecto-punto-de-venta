# pip install mysql-connector-python
import mysql.connector 

class Cconexion:


    def ConexionBasedatos():

        try:
            Conexion = mysql.connector.connect(user='root', password='root',
                                                host='127.0.0.1',
                                                database='papeleria',
                                                port='3306')
            
            print("Conexion Correcta")

            return Conexion


        except mysql.connector.Error as error:

            print("Error al conectarse a la base de Datos{}".format(error))

    ConexionBasedatos()
