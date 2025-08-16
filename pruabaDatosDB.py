
def mostrarclientes(interfaz.ventanalogin,self,):
    try:

        cone = Cconexion.ConexionBasedatos()
        cursor = cone.cursor()

        usuario=self.txtUser.get()
        passw=self.paswEn.get()

        cursor.execute("select * from logeo where usuario=%s and passw=%s;",(usuario,passw))
        
        miresultado=cursor.fetchall()

        print(miresultado)
        for row in miresultado:
                usuario1=row[1]
                pasww=row[2]
            
        if(usuario1==self.txtUser.get() and pasww==self.paswEn.get()):
            self.frameLogin.pack_forget()#aqui ocultamos la ventana login
            self.ventana_menu()#aqui abrimos el segundo menu



        cone.commit()
        cone.close()

        return miresultado
    
    except mysql.connector.Error as error:
        print("Error al mostrar datos {}".format(error))