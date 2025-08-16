








class Datos():



    def guardarRegistros(self):
        

        try:
            if self.textpro is None or self.textpro is None or self.textPre is None:
                print("Las widgets no estan inicializados")
                return
            
            
            nombre = self.textpro.get()
            cantidad = self.textCant.get()
            precio = self.textPre.get()
            

            solicitud.ingresarCLientes( nombre,cantidad, precio)

            messagebox.showinfo("Informacion","Los datos fueron guardados")

            
            
            
                #limpiamos los campos
            self.textpro.delete(0, END)
            self.textCant.delete(0, END)
            self.textPre.delete(0, END)
            

        except ValueError as error:
            print("error al guardar los datos{}".format(error))

        