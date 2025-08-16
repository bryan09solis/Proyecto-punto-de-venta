from conexion import *

class solicitud:
    def ingresarCLientes(nombre_provedor,cel_provedor,direccion):

            try:
                cone = Cconexion.ConexionBasedatos()
                cursor = cone.cursor()
                sql= "insert into provedor(nombre_provedor,cel_provedor,direccion)values(%s,%s,%s);"
                valores=(nombre_provedor,cel_provedor,direccion)
                cursor.execute(sql,valores)
                cone.commit()
                print(cursor.rowcount,"Registro Ingresado")
                cone.close()


            except mysql.connector.Error as error:
                print("Error de ingreso de datos {}".format(error))


    def mostrarclientes():
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()
            cursor.execute("select id_provedor,nombre_provedor,cel_provedor,direccion from provedor;")
            
            miresultado=cursor.fetchall()
            cone.commit()
            cone.close()

            return miresultado
        
        except mysql.connector.Error as error:
            print("Error al mostrar datos {}".format(error))

    
    def MostrarProvedor():
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()
            cursor.execute("select id_provedor,nombre_provedor from provedor;")
            
            miresultado=cursor.fetchall()
            cone.commit()
            cone.close()
        
            return miresultado
        
        except mysql.connector.Error as error:
            print("Error al mostrar datos {}".format(error))



    def ingresarProducto(nombre_art,cantidad_art,precio_art,id_provedor):

            try:
                cone = Cconexion.ConexionBasedatos()
                cursor = cone.cursor()
                sql= "insert into articulos (nombre_art,cantidad_art,precio_art,id_provedor)values(%s,%s,%s,%s);"
                valores=(nombre_art,cantidad_art,precio_art,id_provedor)
                cursor.execute(sql,valores)
                cone.commit()
                print(cursor.rowcount,"Registro Ingresado")
                cone.close()


            except mysql.connector.Error as error:
                print("Error de ingreso de datos {}".format(error))


    def mostrarProductos():
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()
            cursor.execute("SELECT id_art,nombre_art,cantidad_art,precio_art,nombre_provedor FROM articulos INNER JOIN provedor ON provedor.id_provedor = articulos.id_provedor;")
            
            miresultado=cursor.fetchall()
            cone.commit()
            cone.close()
        
            return miresultado
        
        except mysql.connector.Error as error:
            print("Error al mostrar datos {}".format(error))



    def mostrarProductosPara_Venta():
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()
            cursor.execute("select nombre_art,precio_art from articulos;")
            
            miresultado=cursor.fetchall()
            cone.commit()
            cone.close()
        
            return miresultado
        
        except mysql.connector.Error as error:
            print("Error al mostrar datos {}".format(error))

    def mostrarclientesVenta():
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()
            cursor.execute("select * from clientes;")
            
            miresultado=cursor.fetchall()
            cone.commit()
            cone.close()
        
            return miresultado
        
        except mysql.connector.Error as error:
            print("Error al mostrar datos {}".format(error))



    def ingresarCliente(nombre_cliente,apPaterno,apMaterno,tel_cliente,rfc,numcliente):

            try:
                cone = Cconexion.ConexionBasedatos()
                cursor = cone.cursor()
                sql= "insert into clientes(nombre_cliente,apPaterno, apMaterno,tel_cliente,rfc,numcliente)values(%s,%s,%s,%s,%s,%s);"
                valores=(nombre_cliente,apPaterno,apMaterno,tel_cliente,rfc,numcliente)
                cursor.execute(sql,valores)
                cone.commit()
                print(cursor.rowcount,"Registro Ingresado")
                cone.close()


            except mysql.connector.Error as error:
                print("Error de ingreso de datos {}".format(error))

    def ingresarVenta(nombre_cliente,apPaterno,apMaterno,tel_cliente,rfc,numcliente):

            try:
                cone = Cconexion.ConexionBasedatos()
                cursor = cone.cursor()
                sql= "insert into clientes(nombre_cliente,apPaterno, apMaterno,tel_cliente,rfc,numcliente)values(%s,%s,%s,%s,%s,%s);"
                valores=(nombre_cliente,apPaterno,apMaterno,tel_cliente,rfc,numcliente)
                cursor.execute(sql,valores)
                cone.commit()
                print(cursor.rowcount,"Registro Ingresado")
                cone.close()


            except mysql.connector.Error as error:
                print("Error de ingreso de datos {}".format(error))


    def mirarClientes():
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()
            cursor.execute("select id_clientes,nombre_cliente,numcliente  from clientes;")
            
            miresultado=cursor.fetchall()
            cone.commit()
            cone.close()
        
            return miresultado
        
        except mysql.connector.Error as error:
            print("Error al mostrar datos {}".format(error))


    def ingresarVenta(numVenta,numcliente,id_cliente):

            try:
                cone = Cconexion.ConexionBasedatos()
                cursor = cone.cursor()
                sql= "insert into ventas(numVenta,numcliente,id_cliente)values(%s,%s,%s);;"
                valores=(numVenta,numcliente,id_cliente)
                cursor.execute(sql,valores)
                cone.commit()
                print(cursor.rowcount,"Registro Ingresado")
                cone.close()


            except mysql.connector.Error as error:
                print("Error de ingreso de datos {}".format(error))


    def mostrarIdCliente():
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()
            cursor.execute("select id_clientes from clientes;")
            
            miresultado=cursor.fetchall()
            cone.commit()
            cone.close()
        
            return miresultado
        
        except mysql.connector.Error as error:
            print("Error al mostrar datos {}".format(error))
    def mostrarnumCliente():
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()
            cursor.execute("select numcliente from clientes;")
            
            miresultado=cursor.fetchall()
            cone.commit()
            cone.close()
        
            return miresultado
        
        except mysql.connector.Error as error:
            print("Error al mostrar datos {}".format(error))



    def mostrarCliente():
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()
            cursor.execute("select id_clientes,numcliente from clientes;")
            
            miresultado=cursor.fetchall()
            cone.commit()
            cone.close()
        
            return miresultado
        
        except mysql.connector.Error as error:
            print("Error al mostrar datos {}".format(error))


    def ingresarVentaCompelta(fecha, cantidad, precio,id_ventas):

            try:
                cone = Cconexion.ConexionBasedatos()
                cursor = cone.cursor()
                sql= "insert into  detalles(fecha, cantidad,precio,id_ventas)values(%s,%s,%s,%s); "
                valores=(fecha, cantidad, precio,id_ventas)
                cursor.execute(sql,valores)
                cone.commit()
                print(cursor.rowcount,"Registro Ingresado")
                cone.close()


            except mysql.connector.Error as error:
                print("Error de ingreso de datos {}".format(error))


    def mostrarIdVenta():
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()
            cursor.execute("select id_ventas from clientes;")
            
            miresultado=cursor.fetchall()
            cone.commit()
            cone.close()
        
            return miresultado
        
        except mysql.connector.Error as error:
            print("Error al mostrar datos {}".format(error))



    def mostrarDetallesdeVenta():
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()
            cursor.execute("SELECT numVenta,numCliente,fecha,cantidad,precio FROM ventas INNER JOIN detalles ON ventas.id_ventas = detalles.id_ventas;")
            
            miresultado=cursor.fetchall()
            cone.commit()
            cone.close()
        
            return miresultado
        
        except mysql.connector.Error as error:
            print("Error al mostrar datos {}".format(error))
    def mostrarIdVNumEntas():
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()
            cursor.execute("select id_ventas,numCliente from ventas;")
            
            miresultado=cursor.fetchall()
            cone.commit()
            cone.close()
        
            return miresultado
        
        except mysql.connector.Error as error:
            print("Error al mostrar datos {}".format(error))
    def mostrarIdVEntas():
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()
            cursor.execute("select id_ventas from ventas;")
            
            miresultado=cursor.fetchall()
            cone.commit()
            cone.close()
        
            return miresultado
        
        except mysql.connector.Error as error:
            print("Error al mostrar datos {}".format(error))
    def mostraridsig():
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()
            cursor.execute("select max(id_ventas) from ventas;")

            
            miresultado=cursor.fetchall()
            cone.commit()
            cone.close()
        
            return miresultado
        
        except mysql.connector.Error as error:
            print("Error al mostrar datos {}".format(error))
