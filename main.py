from tkinter import *
import ttkbootstrap as tb
from tkinter import ttk
from basemain import *
from tkinter import messagebox
from prueba import *
from basemain import *

from datetime import date
from datetime import datetime

#Día actual

class interfaz(tb.Window,Tk, Cconexion):
    
    def __init__(self):
        super().__init__()
        self.ventaLogin()
        
        

    def ventaLogin(self):
        self.frameLogin=Frame(self)
        self.frameLogin.pack()

        self.lblFrame=LabelFrame(self.frameLogin,text="Acesso",font=("Cans MS", 11),width=50,height=20)
        self.lblFrame.pack(padx=140,pady=140,)

        sesionlbl=Label(self.lblFrame,text="Inicio de Sesion",font= ("Cans MS",11))
        sesionlbl.pack()
        self.txtUser=ttk.Entry(self.lblFrame,justify=CENTER)
        self.txtUser.pack(padx=111,pady=22)

        paswlbl=Label(self.lblFrame,text="contrasena",font= ("Cans MS",11))
        paswlbl.pack()
        self.paswEn=ttk.Entry(self.lblFrame,justify=CENTER)
        self.paswEn.configure(show='*')
        self.paswEn.pack(padx=10,pady=10)

        
        Saltado=tb.Button(self.lblFrame,text="Ingresar",width=34,command=self.logeoTEmp,bootstyle="success")
        Saltado.pack(padx=10,pady=10)

    def ventana_menu(self):
        self.frameLeft=Frame(self,width=200)
        self.frameLeft.grid(row=0,column=0,sticky=NSEW)
        self.frameCenter=Frame(self,width=200)
        self.frameCenter.grid(row=0,column=1,sticky=NSEW)
        self.frameRight=Frame(self,width=200)
        self.frameRight.grid(row=0,column=2,sticky=NSEW)
        self.FrameVenta=Frame(self,width=100)
        self.FrameVenta.grid(row=11,column=4,sticky=NSEW)
        
        BntProductos=Button(self.frameLeft,text="Productos",width=11,height=1,font=("Cans MS",22),command=lambda:[self.cerrarlblcentral(),self.cerrarlblderecho(),self.cerrarlblvender(),self.productos()])
        BntProductos.grid(row=0,column=0,padx=10,pady=10)
        BntClientes=Button(self.frameLeft,text="Clientes",width=11,height=1,font=("Cans MS",22),command=lambda:[self.cerrarlblcentral(),self.cerrarlblderecho(),self.cerrarlblvender(),self.clientes()])
        BntClientes.grid(row=1,column=0,padx=10,pady=11)
        BtnVentas=Button(self.frameLeft,text="Vender",width=11,height=1,font=("Cans MS",22),command=lambda:[self.cerrarlblcentral(),self.cerrarlblderecho(),self.cerrarlblvender(),self.ventas()])
        BtnVentas.grid(row=2,column=0,padx=10,pady=11)
        BntProvedores=Button(self.frameLeft,text="Provedores",width=11,height=1,font=("Cans MS",22),command=lambda:[self.cerrarlblcentral(),self.cerrarlblderecho(),self.cerrarlblvender(),self.provedores()])
        BntProvedores.grid(row=3,column=0,padx=10,pady=11)
        BtnInventario=Button(self.frameLeft,text="Ventas",width=11,height=1,font=("Cans MS",22),command=lambda:[self.cerrarlblcentral(),self.cerratodo(),self.VentasRegistradas()])
        BtnInventario.grid(row=4,column=0,padx=10,pady=11)
        BntProductos=Button(self.frameLeft,text="Salir",width=11,height=1,font=("Cans MS",22),command=self.destroy)
        BntProductos.grid(row=5,column=0,padx=10,pady=10)




        lbl2=Label(self.frameCenter,text="Aqui pondremos datos izq",width=55)
        lbl2.grid(row=0,column=0,padx=10,pady=10)

        lbl3=Label(self.frameRight,text="Aqui pondremos datos izq",width=33)
        lbl3.grid(row=0,column=0,padx=10,pady=10)
  
    def logeoTEmp(self):
        self.frameLogin.pack_forget()#aqui ocultamos la ventana login
        self.ventana_menu()#aqui abrimos el segundo menu
    
    def logueo(self):


        try:

            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()

            Ususario=self.txtUser.get()
            contrasena=self.paswEn.get()

            cursor.execute("select * from logeo where Ususario=%s and contrasena=%s;",(Ususario,contrasena))
            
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
            messagebox.showerror("acceso","El usuario o contrasena son incorrectos")


    def usuarios(self):
        self.frameListausarios=LabelFrame(self.frameCenter)
        self.frameListausarios.grid(row=0,column=0,columnspan=2,sticky=NSEW)

        self.lblFrameBotonesListUsu=Label(self.frameListausarios)
        self.lblFrameBotonesListUsu.grid(row=0,column=0,sticky=NSEW,padx=22,pady=22)

        BtnNuevoUsuario=tb.Button(self.lblFrameBotonesListUsu,text="Nuevo",width=15,bootstyle="success")
        BtnNuevoUsuario.grid(row=0,column=0,padx=5,pady=5)

        BtnModificar=tb.Button(self.lblFrameBotonesListUsu,text="Modificar",width=15,bootstyle="success")
        BtnModificar.grid(row=0,column=1,padx=5,pady=5)

        BtnEliminar=tb.Button(self.lblFrameBotonesListUsu,text="Elininar",width=15,bootstyle="success")
        BtnEliminar.grid(row=0,column=2,padx=5,pady=5)
        
        self.frameBusquedaUsuario=LabelFrame(self.frameListausarios)
        self.frameBusquedaUsuario.grid(row=1,column=0,sticky=NSEW,padx=10,pady=10)

        Busqueda=Entry(self.frameBusquedaUsuario,width=11)
        Busqueda.grid(row=0,column=0,padx=5, pady=5)

        #================tree view ============
        self.lblFrameTreeListaUsu=LabelFrame(self.frameListausarios)
        self.lblFrameTreeListaUsu.grid(row=2,column=0,sticky=NSEW,padx=10,pady=10)

        columnas=("codigo","nombre","clave", "rol")
        tree_listaUsuarios=tb.Treeview(self.lblFrameTreeListaUsu,columns=columnas,
                                        height=17,show="headings",bootstyle='dark')
        tree_listaUsuarios.grid(row=0,column=0)

        tree_listaUsuarios.heading("codigo",text="Código",anchor=W)
        tree_listaUsuarios.heading("nombre",text="Nombre",anchor=W)
        tree_listaUsuarios.heading("clave",text="Clave",anchor=W)
        tree_listaUsuarios.heading("rol",text="Rol",anchor=W)
        tree_listaUsuarios['displaycolumns']=("codigo","nombre","rol")

        #scrolbar

        treeScrol=tb.Scrollbar(self.lblFrameTreeListaUsu,bootsyle='success-round')
        treeScrol.grid(row=2,column=1)
        #configurar el scrolbar
        treeScrol.config(command=tree_listaUsuarios.yview)

#======Productos===========
    def productos(self):

        self.frameListaProductos=LabelFrame(self.frameCenter)
        self.frameListaProductos.grid(row=0,column=0,columnspan=2,sticky=NSEW,padx=11,pady=11)

        self.lblFrameBotonesListUsu=Label(self.frameListaProductos,padx=11,pady=11)
        self.lblFrameBotonesListUsu.grid(row=0,column=0,sticky=NSEW)

        BtnNuevoUsuario=tb.Button(self.lblFrameBotonesListUsu,text="Nuevo",width=15,bootstyle="success",command=self.NuevoProducto)
        BtnNuevoUsuario.grid(row=0,column=0,padx=5,pady=5)

        BtnModificar=tb.Button(self.lblFrameBotonesListUsu,text="Modificar",width=15,bootstyle="success")
        BtnModificar.grid(row=0,column=1,padx=5,pady=5)

        BtnEliminar=tb.Button(self.lblFrameBotonesListUsu,text="Elininar",width=15,bootstyle="success",command=lambda:[self.eleminarProductoBtn()])
        BtnEliminar.grid(row=0,column=2,padx=5,pady=5)
        
        self.frameBusquedaProducto=LabelFrame(self.frameListaProductos)
        self.frameBusquedaProducto.grid(row=1,column=0,sticky=NSEW,padx=22,pady=22)

        self.Busqueda=Entry(self.frameBusquedaProducto,width=133)
        self.Busqueda.grid(row=0,column=0,padx=5, pady=5)
        self.Busqueda.bind('<Key>',self.buscarProvedor)
        #================tree view ============
        self.lblFrameTreeListaUsu=LabelFrame(self.frameListaProductos,width=44)
        self.lblFrameTreeListaUsu.grid(row=2,column=0,sticky=NSEW,padx=22,pady=22)

        self.tree= ttk.Treeview(self.lblFrameTreeListaUsu, columns=("Id","Nombre","Cantidad","Precio","Provedor"), show='headings',height=15)
        self.tree.column("#1", anchor=CENTER,width=33)
        self.tree.heading("#1", text="Id")
        self.tree.column("#2", anchor=CENTER)
        self.tree.heading("#2", text="Nombre")
        self.tree.column("#3", anchor=CENTER)
        self.tree.heading("#3", text="Cantidad")
        self.tree.column("#4", anchor=CENTER)
        self.tree.heading("#4", text="Precio")
        self.tree.column("#5", anchor=CENTER)
        self.tree.heading("#5", text="Provedor ")
        self.tree.grid(row=0,column=0,padx=5,pady=5)

        for row in solicitud.mostrarProductos():
           self.tree.insert("","end",values=row)
        #=======Seleccionar datos de la tabal======

        self.tree.bind("<<TreeviewSelect>>",self.seleccionar_Producto)

        #ejecutar la funcion de hacer click y mostrar el resultado en los Entrys 
        
        #scrolbar
        treeScrol=tb.Scrollbar(self.lblFrameTreeListaUsu,bootstyle="light-round")
        treeScrol.grid(row=0,column=1,padx=2,pady=2)
        #configurar el scrolbar
        treeScrol.config(command=self.tree.yview)

    def NuevoProducto(self):

        self.LabelFrameProducto=LabelFrame(self.frameRight)
        self.LabelFrameProducto.grid(row=0,column=0,columnspan=2,sticky=NSEW,padx=11,pady=11)
        
        self.lblFrame_Agregar=tb.Labelframe(self.LabelFrameProducto,bootstyle="light")
        self.lblFrame_Agregar.grid(row=0,column=0,sticky=NSEW,padx=22,pady=11,columnspan=2)

        LblNuevoProducto=tb.Label(self.lblFrame_Agregar,text="Agregar Producto",bootstyle="warning")
        LblNuevoProducto.grid(row=0,column=0,sticky=NSEW,padx=3,pady=1)

        self.FrameBotonesPantalla=LabelFrame(self.LabelFrameProducto)
        self.FrameBotonesPantalla.grid(row=1,column=0,sticky=NSEW,padx=22,pady=11,columnspan=2)


        Nombre_Producto=tb.Label(self.FrameBotonesPantalla,text="Nombre del Producto",bootstyle="info")
        Nombre_Producto.grid(row=0,column=0,sticky=NSEW,padx=22,pady=22)
        self.Nombre_ProductoEntry=ttk.Entry(self.FrameBotonesPantalla)
        self.Nombre_ProductoEntry.grid(row=0,column=1,padx=11,pady=11)
        
        Precio_Producto=tb.Label(self.FrameBotonesPantalla,text="Cantidad",bootstyle="info")
        Precio_Producto.grid(row=1,column=0,sticky=NSEW,padx=22,pady=22)
        self.Precio_ProductoEntry=ttk.Entry(self.FrameBotonesPantalla)
        self.Precio_ProductoEntry.grid(row=1,column=1,padx=11,pady=11)

        Cantidad_Producto=tb.Label(self.FrameBotonesPantalla,text="Precio",bootstyle="info")
        Cantidad_Producto.grid(row=2,column=0,sticky=NSEW,padx=22,pady=22)
        self.Cantidad_Producto_Entry=ttk.Entry(self.FrameBotonesPantalla)
        self.Cantidad_Producto_Entry.grid(row=2,column=1,padx=11,pady=11)


        self.FrameBtnGuadar_Nuevo_Producto=Frame(self.LabelFrameProducto)
        self.FrameBtnGuadar_Nuevo_Producto.grid(row=3,column=0,padx=3,pady=3)
        self.FrameBtnCerrar_Nuevo_Producto=Frame(self.LabelFrameProducto)
        self.FrameBtnCerrar_Nuevo_Producto.grid(row=3,column=1,padx=3,pady=3)
        

        
        
        
        Valor_Obtenido_Combo=StringVar()

        Cantidad_Producto=tb.Label(self.FrameBotonesPantalla,text="Provedor",bootstyle="info")
        Cantidad_Producto.grid(row=3,column=0,sticky=NSEW,padx=22,pady=22)
        self.BotonCombo=ttk.Combobox(self.FrameBotonesPantalla,textvariable=Valor_Obtenido_Combo)
        self.BotonCombo.grid(row=3,column=1,padx=11,pady=11)
        self.BotonCombo["values"] = solicitud.MostrarProvedor()
        

        


        BotonGuardar=Button(self.FrameBtnGuadar_Nuevo_Producto,text="Guardar",padx=5,pady=5,command=self.agregarProducto)
        BotonGuardar.grid(row=1,column=0,padx=4,pady=4)
        BotonCerrar=Button(self.FrameBtnCerrar_Nuevo_Producto,command=self.cerrarlblderecho,text="Cerrar",padx=5,pady=5)
        BotonCerrar.grid(row=1,column=0,padx=4,pady=4)

    def eleminarProductoBtn(self):
        self.FrameEliminar=LabelFrame(self.frameRight)
        self.FrameEliminar.grid(row=0,column=0,columnspan=2,sticky=NSEW,padx=11,pady=11)
        
        self.FrameELminarProducto=tb.Labelframe(self.FrameEliminar,bootstyle="light")
        self.FrameELminarProducto.grid(row=0,column=0,sticky=NSEW,padx=22,pady=11,columnspan=2)

        LblElimnarTExt=tb.Label(self.FrameELminarProducto,text="Eliminar Provedor",bootstyle="warning")
        LblElimnarTExt.grid(row=0,column=0,sticky=NSEW,padx=3,pady=1)

        self.LblFrameBtnsEliminar=LabelFrame(self.FrameEliminar)
        self.LblFrameBtnsEliminar.grid(row=1,column=0,sticky=NSEW,padx=22,pady=11,columnspan=2)

        Idpdocutoeliminar=tb.Label(self.LblFrameBtnsEliminar,text="Id del producto",bootstyle="info")
        Idpdocutoeliminar.grid(row=0,column=0,sticky=NSEW,padx=22,pady=22)
        self.idProducto_EliminarEntry=ttk.Entry(self.LblFrameBtnsEliminar)
        self.idProducto_EliminarEntry.grid(row=0,column=1,padx=11,pady=11)

        NombreProductoEliminar=tb.Label(self.LblFrameBtnsEliminar,text="Nombre del producto",bootstyle="info")
        NombreProductoEliminar.grid(row=1,column=0,sticky=NSEW,padx=22,pady=22)
        self.ProductoEliminarEntry=ttk.Entry(self.LblFrameBtnsEliminar)
        self.ProductoEliminarEntry.grid(row=1,column=1,padx=11,pady=11)
        
        self.BotonGuardarCmaios=Frame(self.LblFrameBtnsEliminar)
        self.BotonGuardarCmaios.grid(row=3,column=0,padx=3,pady=3)
        self.cerrarElimnar=Frame(self.LblFrameBtnsEliminar)
        self.cerrarElimnar.grid(row=3,column=1,padx=3,pady=3)

        botonEliminar=Button(self.BotonGuardarCmaios,command=self.Eliminar_producto,text="Guardar",padx=5,pady=5)
        botonEliminar.grid(row=1,column=0,padx=4,pady=4)
        botonCerrarEliminar=Button(self.cerrarElimnar,command=self.cerrarlblderecho,text="Cerrar",padx=5,pady=5)
        botonCerrarEliminar.grid(row=1,column=0,padx=4,pady=4)

    def agregarProducto(self):
        

        try:
            
            valor=self.BotonCombo.get()
            
            for i in range(2):
                valornuevo=str(valor[i])

            print(valornuevo)

            for row in range(1):
                guardar=str(valor[row])
            lista=(guardar+valornuevo)
            print("el valor de provedor es",lista)   
             

                
            nombre_art = self.Nombre_ProductoEntry.get()
            cantidad_art = self.Cantidad_Producto_Entry.get()
            precio_art = self.Precio_ProductoEntry.get()
            id_provedor=lista
            

            solicitud.ingresarProducto(nombre_art,cantidad_art,precio_art,id_provedor)

            messagebox.showinfo("Informacion","Los datos fueron guardados")

            self.actualizarTree_Producto()
                
                
                    #limpiamos los campos
            self.Nombre_ProductoEntry.delete(0, END)
            self.Precio_ProductoEntry.delete(0, END)
            self.Cantidad_Producto_Entry.delete(0, END)
            self.BotonCombo.delete(0,END)

            print(self.datos)

        except ValueError as error:
            print("error al guardar los datos{}".format(error))

    def actualizarTree_Producto(self):


        
        try:
            #borrar todos los elementos actuales del Treeview
            self.tree.delete(*self.tree.get_children())
            #obtenes los nuevos datos que deceamos mostrar 

            datos= solicitud.mostrarProductos()

            #insertar nuevamente los datos 
            for row in datos:
                self.tree.insert("","end",values=row)

        except ValueError as error:
            print("error al guardar los datos{}".format(error))

    def seleccionar_Producto(self,event):
        try: 
        
        #obtener el id del elemento seleccionado 

            itemseleccionado1 = self.tree.focus()
            if itemseleccionado1:    
                values=self.tree.item(itemseleccionado1)['values']
                #estableces los valores en los wid
                self.idProducto_EliminarEntry.delete(0,END)
                self.idProducto_EliminarEntry.insert(0, values[0])

                self.ProductoEliminarEntry.delete(0,END)
                self.ProductoEliminarEntry.insert(0, values[1])
            
               

                 

        except ValueError as error:
            print("error al seleccionar registro{}".format(error))

    def Eliminar_producto(self):
         
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()

            sql= "delete from articulos where id_art=%s;"
        
            valores=(self.idProducto_EliminarEntry.get(),)
            cursor.execute(sql,valores)
            cone.commit()
            print(cursor.rowcount," Registro Eliminado")
            cone.close()
            messagebox.showinfo("Informacion","Los datos fueron Eliminados")

            self.actualizarTree_Producto()
        except mysql.connector.Error as error:
            print("Error de eliminacion {}".format(error))

#======VEntas Registradas======
    def VentasRegistradas(self):

        self.FramePrincipal=LabelFrame(self.frameCenter)
        self.FramePrincipal.grid(row=0,column=0,padx=11,pady=11)

        self.treeRegistros=ttk.Treeview(self.FramePrincipal, columns=("Num de Venta","Num Cliente","Fecha","Cantidad","Precio"), show='headings',height=33)
        self.treeRegistros.column("#1", anchor=CENTER)
        self.treeRegistros.heading("#1", text="Num de Venta")
        self.treeRegistros.column("#2", anchor=CENTER)
        self.treeRegistros.heading("#2", text="Num Cliente")
        self.treeRegistros.column("#3", anchor=CENTER)
        self.treeRegistros.heading("#3", text="Fecha")
        self.treeRegistros.column("#4", anchor=CENTER)
        self.treeRegistros.heading("#4", text="Cantidad")
        self.treeRegistros.column("#5", anchor=CENTER)
        self.treeRegistros.heading("#5", text="Precio")
        self.treeRegistros.grid(row=0,column=0,padx=11,pady=11,rowspan=7)

        for row in solicitud.mostrarDetallesdeVenta():
           self.treeRegistros.insert("","end",values=row)
        #=======Seleccionar datos de la tabal======

#======Ventas=======

    def ventas(self):

        #=====Label Central Vista Productos=====
        self.lblVista_Productos=LabelFrame(self.frameCenter)
        self.lblVista_Productos.grid(row=0,column=0,padx=5,pady=22)

        self.BotonesAgregarFrame=Frame(self.lblVista_Productos)
        self.BotonesAgregarFrame.grid(row=0,column=1,pady=5,padx=11)

        self.BotonAgregarlbl=Button(self.BotonesAgregarFrame,text="Agregar",width=22,font=("Arial",18),command=self.Agregado_de_Venta)
        self.BotonAgregarlbl.grid(row=0,column=0,padx=1,pady=1)

        
        #========Label Producto a agregar==========
        self.frameListaProductos=Frame(self.BotonesAgregarFrame)
        self.frameListaProductos.grid(row=2,column=0,sticky=NSEW,padx=11,pady=11)
    
        self.lblFrameBotonesListUsu=LabelFrame(self.frameListaProductos)
        self.lblFrameBotonesListUsu.grid(row=1,column=0,sticky=NSEW,padx=11,pady=11,columnspan=2)

        NameProdu=tb.Label(self.lblFrameBotonesListUsu,text="Nombre del Producto",bootstyle="info")
        NameProdu.grid(row=0,column=0,sticky=NSEW,padx=22,pady=22)

        self.textpro=ttk.Entry(self.lblFrameBotonesListUsu)
        self.textpro.grid(row=0,column=1,padx=11,pady=11)

        CantPro=tb.Label(self.lblFrameBotonesListUsu,text="Cantidad",bootstyle="info")
        CantPro.grid(row=1,column=0,sticky=NSEW,padx=22,pady=22)

        self.textCant=ttk.Entry(self.lblFrameBotonesListUsu)
        self.textCant.grid(row=1,column=1,padx=11,pady=11)
        
        PrecioPro=tb.Label(self.lblFrameBotonesListUsu,text="Precio",bootstyle="info")
        PrecioPro.grid(row=2,column=0,sticky=NSEW,padx=22,pady=22)

        self.textPre=ttk.Entry(self.lblFrameBotonesListUsu)
        self.textPre.grid(row=2,column=1,padx=11,pady=11)

        self.lblButtonGuardar=Frame(self.frameListaProductos)
        self.lblButtonGuardar.grid(row=3,column=0,padx=3,pady=3)
        self.lblButtonCerrar=Frame(self.frameListaProductos)
        self.lblButtonCerrar.grid(row=3,column=1,padx=3,pady=3)
        
        #self.selccionCantidad=IntVar()
        #self.CantidadCombo=ttk.Combobox(self.BotonesAgregarFrame,values=["Masculino", "Femenino", "Otro"],width=22, textvariable=self.selccionCantidad)
        #self.CantidadCombo.grid(row=4, column=0,padx=11,pady=11)
        #self.selccionCantidad.set("Elige una opcion")

        self.TreeProductosVentas=ttk.Treeview(self.lblVista_Productos, columns=("Nombre del Producto","Precio"), show='headings',height=33)
        self.TreeProductosVentas.column("#1", anchor=CENTER)
        self.TreeProductosVentas.heading("#1", text="Nombre del Producto")
        self.TreeProductosVentas.column("#2", anchor=CENTER)
        self.TreeProductosVentas.heading("#2", text="Precio")
        self.TreeProductosVentas.grid(row=0,column=0,padx=1,pady=1,rowspan=7)

        for row in solicitud.mostrarProductosPara_Venta():
           self.TreeProductosVentas.insert("","end",values=row)
        #=======Seleccionar datos de la tabal======

        self.TreeProductosVentas.bind("<<TreeviewSelect>>",self.Seleccionar_ArtPara_Venta)
    #=======Label Derecho Vista de Agregados======

        self.lblAgregadosVentas=LabelFrame(self.frameRight)
        self.lblAgregadosVentas.grid(row=0,column=0,padx=5,pady=22)

        
        self.Vista_de_agregados=ttk.Treeview(self.lblAgregadosVentas, columns=("Nombre del Producto","Cantidad","Precio"), show='headings',height=33)
        self.Vista_de_agregados.column("#1", anchor=CENTER)
        self.Vista_de_agregados.heading("#1", text="Nombre del Producto")
        self.Vista_de_agregados.column("#2", anchor=CENTER)
        self.Vista_de_agregados.heading("#2", text="Cantidad")
        self.Vista_de_agregados.column("#3", anchor=CENTER)
        self.Vista_de_agregados.heading("#3", text="Precio")
        self.Vista_de_agregados.grid(row=0,column=0,padx=1,pady=1,rowspan=7)


        self.lblVender=Button(self.BotonesAgregarFrame,text="Vender",width=15,padx=5,pady=5,font=("Cans MS",18),command=lambda:[self.seVendio(),self.mostrar_total()])
        self.lblVender.grid(row=4,column=0,padx=11,pady=11)

    def Seleccionar_ArtPara_Venta(self,event):
        try: 
        
        #obtener el id del elemento seleccionado 

            itemseleccionadoVEnta = self.TreeProductosVentas.focus()
            if itemseleccionadoVEnta:    
                values = self.TreeProductosVentas.item(itemseleccionadoVEnta)['values']
                #estableces los valores en los wid
                self.textpro.delete(0,END)
                self.textpro.insert(0, values[0])

                
                self.textPre.delete(0,END)
                self.textPre.insert(0, values[1])

               
        except ValueError as error:
            print("error al seleccionar registro{}".format(error))

    def Agregado_de_Venta(self):

        self.Vista_de_agregados.insert(parent='',index='end',
                                       values=(self.textpro.get(),
                                               self.textCant.get(),
                                               self.textPre.get()))
        
        self.textpro.delete(0,END)
        self.textCant.delete(0,END)
        self.textPre.delete(0,END)

    
    def seVendio(self):
    # Verificar si existe una lista para almacenar ventas
        if not hasattr(self, "ventas1"):  # Si no existe, inicializarla
            self.ventas1 = []

        # Obtener todos los elementos del Treeview
        for child in self.Vista_de_agregados.get_children():
            # Obtener los valores del Treeview (producto, cantidad, precio)
            item = self.Vista_de_agregados.item(child)["values"]
            producto, self.cantidad, precio = item[0], int(item[1]), float(item[2])

            # Calcular el subtotal
            subtotal = self.cantidad * precio

            # Guardar la venta como un diccionario
            self.ventas1.append({
                "producto": producto,
                "cantidad": self.cantidad,
                "precio": precio,
                "subtotal": subtotal
            })

        # Calcular el total acumulado de todas las ventas
        self.total = sum(venta["subtotal"] for venta in self.ventas1)

        # Mostrar las ventas actuales (para depuración o feedback)
        print("Ventas actuales:", self.ventas1)
        print("Total acumulado:", self.total)

        # Limpiar el Treeview después de guardar las ventas
        for child in self.Vista_de_agregados.get_children():
            self.Vista_de_agregados.delete(child)

        # Opcional: mostrar mensaje o actualizar una etiqueta con el total
        print(f"Venta completada. Total a cobrar: {self.total}")

                
    def mostrar_total(self):
    # Crear la ventana emergente para mostrar el total
        if not hasattr(self, "total"):
            messagebox.showerror("Error", "No se ha calculado el total.")
            return

        ventana_total = Toplevel()
        ventana_total.title("Total de la Venta")
        ventana_total.geometry("700x500")  # Tamaño de la ventana
        ventana_total.resizable(True, True)

        # Crear un marco para el contenido
        lblframe = LabelFrame(ventana_total, text="Cobro Total", padx=10, pady=10)
        lblframe.grid(column=0,row=0,padx=10, pady=10)

        # Mostrar el total
        Labeltotal = Label(lblframe, text=f"Total a cobrar: ${self.total:.2f}", font=("Arial", 18))
        Labeltotal.grid(column=0,row=0,pady=10)

        LabeFrame=LabelFrame(ventana_total)
        LabeFrame.grid(row=1,column=0)

        
        self.entry_numVenta = Entry(LabeFrame, font=("Arial", 14), width=11)
        self.entry_numVenta.grid(row=0, column=0, padx=10, pady=10)

        # Mostramos el número de venta inicial

        # Botón para incrementar el número de venta
        self.btn_incrementar = Button(LabeFrame, text="Generar Venta", font=("Arial", 14),command=lambda:[self.nuevaVenta1(),self.detallesVentaaCompleta()])
        self.btn_incrementar.grid(row=1, column=0, padx=10, pady=10)

        self.Clientecombo=StringVar()

    
        self.idcliente=ttk.Combobox(LabeFrame,textvariable=self.Clientecombo)
        self.idcliente.grid(row=3,column=0,padx=11,pady=11)
        self.idcliente["values"] = solicitud.mostrarIdCliente()
        Clientecombonum=StringVar()

        self.numcliente=ttk.Combobox(LabeFrame,textvariable=Clientecombonum)
        self.numcliente.grid(row=4,column=0,padx=11,pady=11)
        self.numcliente["values"] = solicitud.mostrarnumCliente()
        

        self.idCliente=ttk.Entry(LabeFrame,justify=CENTER)
        self.idCliente.grid(row=5,column=0,padx=11,pady=11)
        

        self.treeclienteVenta= ttk.Treeview(LabeFrame, columns=("Id","Nombre Cliente","Num Cliente"), show='headings',height=6)
        self.treeclienteVenta.column("#1", anchor=CENTER,width=33)
        self.treeclienteVenta.heading("#1", text="Id")
        self.treeclienteVenta.column("#2", anchor=CENTER,width=155)
        self.treeclienteVenta.heading("#2", text="Nombre Cliente")
        self.treeclienteVenta.column("#3", anchor=CENTER,width=155)
        self.treeclienteVenta.heading("#3", text="Num Cliente")
        self.treeclienteVenta.grid(row=0,column=1,padx=5,pady=5,rowspan=4)

        for row in solicitud.mirarClientes():
           self.treeclienteVenta.insert("","end",values=row)
           
        self.treeidventa= ttk.Treeview(LabeFrame, columns=("Id""Num Cliente"), show='headings',height=6)
        self.treeidventa.column("#1", anchor=CENTER,width=33)
        self.treeidventa.heading("#1", text="Id")
        self.treeidventa.column("#2", anchor=CENTER,width=155)
        self.treeidventa.heading("#2", text="Num Cliente")
        self.treeidventa.grid(row=5,column=1,padx=5,pady=5,rowspan=4)

        for row in solicitud.mostrarIdVNumEntas():
           self.treeidventa.insert("","end",values=row)
        
        self.maximousuario()


    def nuevaVenta1(self): 
        if self.Clientecombo!="":

            id_cliente=self.idcliente.get()
            numcliente=self.numcliente.get()
            numVenta=self.entry_numVenta.get()
            solicitud.ingresarVenta(numVenta,numcliente,id_cliente)

    def detallesVentaaCompleta(self):

#Fecha actual
        miresultado = None
    
    # Fecha actual
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()
            
            # Realizar la consulta para obtener el id_ventas de los clientes
            cursor.execute("SELECT id_ventas FROM ventas;")
            
            # Verificar si la consulta devuelve algún dato
            miresultado = cursor.fetchall()
            
            # Verificar si se obtuvo un resultado válido
            if not miresultado:
                print("No se encontraron ventas.")
                return  # Salir de la función si no hay resultados
            
            # Commit y cerrar la conexión
            cone.commit()
            cone.close()

        except mysql.connector.Error as error:
            print(f"Error al mostrar datos: {error}")
            return  # Salir de la función si hay un error en la consulta

        # Si la consulta fue exitosa, continuar con la lógica de venta
        id_ventas=self.entry_numVenta.get()
        fecha = datetime.now()
        cantidad = self.cantidad  # Asegúrate de que 'self.cantidad' esté definida
        precio = self.total       # Asegúrate de que 'self.total' esté definida
        
        # Asegurarte de que id_ventas contenga un valor adecuado
        if miresultado is not None:
            # Si miresultado no es vacío, tomar el primer valor de la consulta (suponiendo que es una lista de tuplas)

            # Llamar a la función para registrar la venta completa
            solicitud.ingresarVentaCompelta(fecha, cantidad, precio,id_ventas)
        else:
            print("No se pudo obtener el id_ventas.")

        messagebox.showinfo("Informacion","La Venta a sido Guardada")

                
    def maximousuario(self):

        
        cone = Cconexion.ConexionBasedatos()
        cursor = cone.cursor()
        cursor.execute("select max(id_ventas) from ventas;")
        miresultado=cursor.fetchone()
            
            
        
        for codusu in miresultado:
            if codusu==None:
                ultusu=(int(1))
                self.entry_numVenta.config(state=NORMAL)
                self.entry_numVenta.insert(0,self.ultusu)
                self.entry_numVenta.config(state='readonly')
            if codusu=="":
                self.ultusu=(int(1))
                self.entry_numVenta.config(state=NORMAL)
                self.entry_numVenta.insert(0,self.ultusu)
                self.entry_numVenta.config(state='readonly')
                break
            else:
                self.ultusu=(int(codusu)+1)
                self.entry_numVenta.config(state=NORMAL)
                self.entry_numVenta.insert(0,self.ultusu)
                self.entry_numVenta.config(state='readonly')
    
        cone.commit()
        cone.close()
        


#=====CLIENTES========
    def clientes(self):

        self.framecliente=LabelFrame(self.frameCenter)
        self.framecliente.grid(row=0,column=0,columnspan=2,sticky=NSEW,padx=11,pady=11)

        self.lblCliente=Label(self.framecliente,padx=11,pady=11)
        self.lblCliente.grid(row=0,column=0,sticky=NSEW)

        lblclienteeli=tb.Button(self.lblCliente,text="Nuevo",width=15,bootstyle="success",command=self.nuevocliente)
        lblclienteeli.grid(row=0,column=0,padx=5,pady=5)
        
        btncliente=tb.Button(self.lblCliente,text="Eliminar",width=15,bootstyle="success",command=self.eliminarCliente)
        btncliente.grid(row=0,column=1,padx=5,pady=5)


        #================tree view ============
        self.framecliente=Frame(self.framecliente,width=22)
        self.framecliente.grid(row=1,column=0,sticky=NSEW,padx=11,pady=11)

        self.treecliente= ttk.Treeview(self.framecliente, columns=("Id","Nombre Cliente","Apellido Paterno", "Apellido Materno", "Tel. Cliente","RFC","Num. Cliente"), show='headings',height=15)
        self.treecliente.column("#1", anchor=CENTER,width=33)
        self.treecliente.heading("#1", text="Id")
        self.treecliente.column("#2", anchor=CENTER,width=155)
        self.treecliente.heading("#2", text="Nombre Cliente")
        self.treecliente.column("#3", anchor=CENTER,width=155)
        self.treecliente.heading("#3", text="Apellido Paterno")
        self.treecliente.column("#4", anchor=CENTER,width=155)
        self.treecliente.heading("#4", text="Apellido Materno")
        self.treecliente.column("#5", anchor=CENTER,width=111)
        self.treecliente.heading("#5", text="Tel. Cliente")
        self.treecliente.column("#6", anchor=CENTER,width=111)
        self.treecliente.heading("#6", text="RFC")
        self.treecliente.column("#7", anchor=CENTER,width=155)
        self.treecliente.heading("#7", text="Num. CLiente")
        self.treecliente.grid(row=0,column=0,padx=5,pady=5)
        #====Mostrar Datos de provedor======
        for row in solicitud.mostrarclientesVenta():
           self.treecliente.insert("","end",values=row)
        #=======Seleccionar datos de la tabal======
        self.treecliente.bind("<<TreeviewSelect>>", self.selccionarClienteTree)

    def nuevocliente(self):
        self.framenuevocliente=LabelFrame(self.frameCenter)
        self.framenuevocliente.grid(row=3,column=0,columnspan=2,sticky=NSEW,padx=11,pady=11)
        
        self.lblbtonclientenuevo=tb.Labelframe(self.framenuevocliente,bootstyle="light")
        self.lblbtonclientenuevo.grid(row=0,column=0,sticky=NSEW,padx=22,pady=11,columnspan=2)

        agregarcliente=tb.Label(self.lblbtonclientenuevo,text="Agregar cliente",bootstyle="warning")
        agregarcliente.grid(row=0,column=0,sticky=NSEW,padx=3,pady=1)

        self.lblframeagregarcliente=LabelFrame(self.framenuevocliente)
        self.lblframeagregarcliente.grid(row=1,column=0,sticky=NSEW,padx=22,pady=11,columnspan=2)


        nombrecliente=tb.Label(self.lblframeagregarcliente,text="Nombre del Cliente",bootstyle="info")
        nombrecliente.grid(row=0,column=0,sticky=NSEW,padx=22,pady=22)
        self.nombreclienteentry=ttk.Entry(self.lblframeagregarcliente)
        self.nombreclienteentry.grid(row=0,column=1,padx=11,pady=11)
        
        apPaternocleinte=tb.Label(self.lblframeagregarcliente,text="Apellido Paterno",bootstyle="info")
        apPaternocleinte.grid(row=1,column=0,sticky=NSEW,padx=22,pady=22)
        self.apPaternocleinteentry=ttk.Entry(self.lblframeagregarcliente)
        self.apPaternocleinteentry.grid(row=1,column=1,padx=11,pady=11)

        apMaternocliente=tb.Label(self.lblframeagregarcliente,text="Apellido Materno",bootstyle="info")
        apMaternocliente.grid(row=2,column=0,sticky=NSEW,padx=22,pady=22)
        self.apMaternoclienteentry=ttk.Entry(self.lblframeagregarcliente)
        self.apMaternoclienteentry.grid(row=2,column=1,padx=11,pady=11)

        celularclientelbl=tb.Label(self.lblframeagregarcliente,text="Tel. Cliente",bootstyle="info")
        celularclientelbl.grid(row=3,column=0,sticky=NSEW,padx=22,pady=22)
        self.celularclientelblentry=ttk.Entry(self.lblframeagregarcliente)
        self.celularclientelblentry.grid(row=3,column=1,padx=11,pady=11)

        rfccleinte=tb.Label(self.lblframeagregarcliente,text="RFC",bootstyle="info")
        rfccleinte.grid(row=4,column=0,sticky=NSEW,padx=22,pady=22)
        self.rfccleinteentry=ttk.Entry(self.lblframeagregarcliente)
        self.rfccleinteentry.grid(row=4,column=1,padx=11,pady=11)

        numcliente=tb.Label(self.lblframeagregarcliente,text="Num. cliente",bootstyle="info")
        numcliente.grid(row=5,column=0,sticky=NSEW,padx=22,pady=22)
        self.numclienteentry=ttk.Entry(self.lblframeagregarcliente)
        self.numclienteentry.grid(row=5,column=1,padx=11,pady=11)

        idcliente=tb.Label(self.lblframeagregarcliente,text="Num. Id",bootstyle="info")
        idcliente.grid(row=6,column=0,sticky=NSEW,padx=22,pady=22)
        self.idclienteentry=ttk.Entry(self.lblframeagregarcliente)
        self.idclienteentry.grid(row=6,column=1,padx=11,pady=11)


        self.lblButtonGuardar=Frame(self.framenuevocliente)
        self.lblButtonGuardar.grid(columnspan=2,padx=3,pady=3,row=2)

        botonAgregarCliente=Button(self.lblButtonGuardar,text="Guardar Cambios",width=15,command=self.agregarClientes_DB)
        botonAgregarCliente.grid(row=0,padx=3,pady=3)

        
        botonsalir=Button(self.lblButtonGuardar,text="Cerrar",width=15,command=self.cerrarAgregadoCliente)
        botonsalir.grid(row=0,column=1,padx=3,pady=3)

    def cerrarAgregadoCliente(self):
        self.framenuevocliente=Label(self.frameCenter)
        self.framenuevocliente.grid(row=3,column=0,columnspan=2,sticky=NSEW,padx=11,pady=11)

    def agregarClientes_DB(self):
        try:
          if self.nombreclienteentry is None or self.apPaternocleinteentry is None or self.apMaternoclienteentry is None or self.celularclientelblentry is None or self.rfccleinteentry is None or self.numclienteentry is None:
             messagebox.showinfo("Las widgets no estan inicializados")
             return
            
            
          nombre_cliente= self.nombreclienteentry.get()
          apPaterno = self.apPaternocleinteentry.get()
          apMaterno   = self.apMaternoclienteentry.get()
          tel_cliente   = self.celularclientelblentry.get()
          rfc   = self.rfccleinteentry.get()
          numcliente  = self.numclienteentry.get()  
 
          solicitud.ingresarCliente(nombre_cliente,apPaterno,apMaterno,tel_cliente,rfc,numcliente)

          messagebox.showinfo("Informacion","Los datos fueron guardados")
         
          self.actualizarTreeclientes()
          
            
            
                #limpiamos los campos
          self.nombreclienteentry.delete(0, END)
          self.apPaternocleinteentry.delete(0, END)
          self.apMaternoclienteentry.delete(0, END)
          self.celularclientelblentry.delete(0, END)
          self.rfccleinteentry.delete(0, END)
          self.numclienteentry.delete(0, END)
            

        except ValueError as error:
            print("error al guardar los datos{}".format(error))

    def actualizarTreeclientes(self):

        try:
            #borrar todos los elementos actuales del Treeview
            self.treecliente.delete(*self.treecliente.get_children())
            #obtenes los nuevos datos que deceamos mostrar 

            datos= solicitud.mostrarclientesVenta()

            #insertar nuevamente los datos 
            for row in datos:
                self.treecliente.insert("","end",values=row)

        except ValueError as error:
            print("error al guardar los datos{}".format(error))

    def eliminarCliente(self):
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()

            sql= "delete from clientes where id_clientes=%s;"
        
            valores=(self.idclienteentry.get(),)
            cursor.execute(sql,valores)
            cone.commit()
            print(cursor.rowcount," Registro Eliminado")
            cone.close()
            messagebox.showinfo("Informacion","Los datos fueron Eliminados")

            self.actualizarTreeclientes()

            self.nombreclienteentry.delete(0, END)
            self.apPaternocleinteentry.delete(0, END)
            self.apMaternoclienteentry.delete(0, END)
            self.celularclientelblentry.delete(0, END)
            self.rfccleinteentry.delete(0, END)
            self.numclienteentry.delete(0, END)
            self.idclienteentry.delete(0,  END)
            
        except mysql.connector.Error as error:
            print("Error de eliminacion {}".format(error))

    def selccionarClienteTree(self,event):
        try: 
        
        #obtener el id del elemento seleccionado 

            itemseleccionadocliente = self.treecliente.focus()
            if itemseleccionadocliente:    
                values = self.treecliente.item(itemseleccionadocliente)['values']
                #estableces los valores en los wid
                self.nombreclienteentry.delete(0,END)
                self.nombreclienteentry.insert(0, values[1])

                self.apPaternocleinteentry.delete(0,END)
                self.apPaternocleinteentry.insert(0, values[2])

                self.apMaternoclienteentry.delete(0,END)
                self.apMaternoclienteentry.insert(0, values[3])

                self.celularclientelblentry.delete(0,END)
                self.celularclientelblentry.insert(0, values[4])  

                self.rfccleinteentry.delete(0,END)
                self.rfccleinteentry.insert(0, values[5])   

                self.numclienteentry.delete(0,END)
                self.numclienteentry.insert(0, values[6])   

                self.idclienteentry.delete(0,END)
                self.idclienteentry.insert(0, values[0])   

        except ValueError as error:
            print("error al seleccionar registro{}".format(error))


#=========Provedores=========
    def provedores(self):

        self.framePrinProvedor=LabelFrame(self.frameCenter)
        self.framePrinProvedor.grid(row=0,column=0,columnspan=2,sticky=NSEW,padx=11,pady=11)

        self.labelprincipalPROV=Label(self.framePrinProvedor,padx=11,pady=11)
        self.labelprincipalPROV.grid(row=0,column=0,sticky=NSEW)

        lblProvedorNuevo=tb.Button(self.labelprincipalPROV,text="Nuevo",width=15,bootstyle="success",command=self.nuevoProvedor)
        lblProvedorNuevo.grid(row=0,column=0,padx=5,pady=5)
        lblProvedorModificar=tb.Button(self.labelprincipalPROV,text="Modificar",width=15,bootstyle="success")
        lblProvedorModificar.grid(row=0,column=1,padx=5,pady=5)
        lblProvedorEliminar=tb.Button(self.labelprincipalPROV,text="Eliminar",width=15,bootstyle="success",command=self.EliminarProverInter)
        lblProvedorEliminar.grid(row=0,column=2,padx=5,pady=5)


        #================tree view ============
        self.lblProvedorMain=Frame(self.framePrinProvedor,width=55)
        self.lblProvedorMain.grid(row=1,column=0,sticky=NSEW,padx=11,pady=11)

        self.treeProvedor= ttk.Treeview(self.lblProvedorMain, columns=("Id","Nombre","No. Celular", "Direccion"), show='headings',height=15)
        self.treeProvedor.column("#1", anchor=CENTER)
        self.treeProvedor.heading("#1", text="Id")
        self.treeProvedor.column("#2", anchor=CENTER)
        self.treeProvedor.heading("#2", text="Nombre")
        self.treeProvedor.column("#3", anchor=CENTER)
        self.treeProvedor.heading("#3", text="No. Celular ")
        self.treeProvedor.column("#4", anchor=CENTER)
        self.treeProvedor.heading("#4", text="Direccion ")
        self.treeProvedor.grid(row=0,column=0,padx=5,pady=5)
        #====Mostrar Datos de provedor======
        for row in solicitud.mostrarclientes():
           self.treeProvedor.insert("","end",values=row)
        #=======Seleccionar datos de la tabal======
        self.treeProvedor.bind("<<TreeviewSelect>>", self.seleccionarRegistro)





        #=====Nuevo Provedor=========

    def nuevoProvedor(self):

        self.frameListaProductos=LabelFrame(self.frameRight)
        self.frameListaProductos.grid(row=0,column=0,columnspan=2,sticky=NSEW,padx=11,pady=11)
        
        self.lblFrameBotonesListUsu1=tb.Labelframe(self.frameListaProductos,bootstyle="light")
        self.lblFrameBotonesListUsu1.grid(row=0,column=0,sticky=NSEW,padx=22,pady=11,columnspan=2)

        dtselmi=tb.Label(self.lblFrameBotonesListUsu1,text="Agregar Provedor",bootstyle="warning")
        dtselmi.grid(row=0,column=0,sticky=NSEW,padx=3,pady=1)

        self.lblFrameBotonesListUsu=LabelFrame(self.frameListaProductos)
        self.lblFrameBotonesListUsu.grid(row=1,column=0,sticky=NSEW,padx=22,pady=11,columnspan=2)


        NomProvedor=tb.Label(self.lblFrameBotonesListUsu,text="Nombre del Provedor",bootstyle="info")
        NomProvedor.grid(row=0,column=0,sticky=NSEW,padx=22,pady=22)
        self.NomProvedorEntry=ttk.Entry(self.lblFrameBotonesListUsu)
        self.NomProvedorEntry.grid(row=0,column=1,padx=11,pady=11)
        
        CelularProvedor=tb.Label(self.lblFrameBotonesListUsu,text="Celular",bootstyle="info")
        CelularProvedor.grid(row=1,column=0,sticky=NSEW,padx=22,pady=22)
        self.CelularProv=ttk.Entry(self.lblFrameBotonesListUsu)
        self.CelularProv.grid(row=1,column=1,padx=11,pady=11)

        DirecioProvedor=tb.Label(self.lblFrameBotonesListUsu,text="Direccion",bootstyle="info")
        DirecioProvedor.grid(row=2,column=0,sticky=NSEW,padx=22,pady=22)
        self.DireccionProvedor=ttk.Entry(self.lblFrameBotonesListUsu)
        self.DireccionProvedor.grid(row=2,column=1,padx=11,pady=11)


        self.lblButtonGuardar=Frame(self.frameListaProductos)
        self.lblButtonGuardar.grid(row=3,column=0,padx=3,pady=3)
        self.lblButtonCerrar=Frame(self.frameListaProductos)
        self.lblButtonCerrar.grid(row=3,column=1,padx=3,pady=3)



        boton1=Button(self.lblButtonGuardar,command=self.guardarRegistrosProvedor,text="Guardar",padx=5,pady=5)
        boton1.grid(row=1,column=0,padx=4,pady=4)
        boton1=Button(self.lblButtonCerrar,command=self.cerrarlblderecho,text="Cerrar",padx=5,pady=5)
        boton1.grid(row=1,column=0,padx=4,pady=4)

    def EliminarProverInter(self):
        self.frameListaProductos=LabelFrame(self.frameRight)
        self.frameListaProductos.grid(row=0,column=0,columnspan=2,sticky=NSEW,padx=11,pady=11)
        
        self.lblFrameBotonesListUsu1=tb.Labelframe(self.frameListaProductos,bootstyle="light")
        self.lblFrameBotonesListUsu1.grid(row=0,column=0,sticky=NSEW,padx=22,pady=11,columnspan=2)

        dtselmi=tb.Label(self.lblFrameBotonesListUsu1,text="Eliminar Provedor",bootstyle="warning")
        dtselmi.grid(row=0,column=0,sticky=NSEW,padx=3,pady=1)

        self.lblFrameBotonesListUsu=LabelFrame(self.frameListaProductos)
        self.lblFrameBotonesListUsu.grid(row=1,column=0,sticky=NSEW,padx=22,pady=11,columnspan=2)

        idProduM=tb.Label(self.lblFrameBotonesListUsu,text="Id del provedor",bootstyle="info")
        idProduM.grid(row=0,column=0,sticky=NSEW,padx=22,pady=22)
        self.idprovedorM=ttk.Entry(self.lblFrameBotonesListUsu)
        self.idprovedorM.grid(row=0,column=1,padx=11,pady=11)

        NomProvedorM=tb.Label(self.lblFrameBotonesListUsu,text="Nombre del Provedor",bootstyle="info")
        NomProvedorM.grid(row=1,column=0,sticky=NSEW,padx=22,pady=22)
        self.NomProvedorEntryM=ttk.Entry(self.lblFrameBotonesListUsu)
        self.NomProvedorEntryM.grid(row=1,column=1,padx=11,pady=11)
        
        CelularProvedorM=tb.Label(self.lblFrameBotonesListUsu,text="Celular",bootstyle="info")
        CelularProvedorM.grid(row=2,column=0,sticky=NSEW,padx=22,pady=22)
        self.CelularProvM=ttk.Entry(self.lblFrameBotonesListUsu)
        self.CelularProvM.grid(row=2,column=1,padx=11,pady=11)

        DirecioProvedorM=tb.Label(self.lblFrameBotonesListUsu,text="Direccion",bootstyle="info")
        DirecioProvedorM.grid(row=3,column=0,sticky=NSEW,padx=22,pady=22)
        self.DireccionProvedorM=ttk.Entry(self.lblFrameBotonesListUsu)
        self.DireccionProvedorM.grid(row=3,column=1,padx=11,pady=11)


        self.lblButtonGuardar=Frame(self.frameListaProductos)
        self.lblButtonGuardar.grid(row=3,column=0,padx=3,pady=3)
        self.lblButtonCerrar=Frame(self.frameListaProductos)
        self.lblButtonCerrar.grid(row=3,column=1,padx=3,pady=3)

        boton1=Button(self.lblButtonGuardar,command=self.eliminiarProvedor,text="Guardar",padx=5,pady=5)
        boton1.grid(row=1,column=0,padx=4,pady=4)
        boton1=Button(self.lblButtonCerrar,command=self.cerrarlblderecho,text="Cerrar",padx=5,pady=5)
        boton1.grid(row=1,column=0,padx=4,pady=4)

    def guardarRegistrosProvedor(self):
        

        try:
          if self.NomProvedorEntry is None or self.CelularProv is None or self.DireccionProvedor is None:
             messagebox.showinfo("Las widgets no estan inicializados")
             return
            
            
          nombre_provedor = self.NomProvedorEntry.get()
          cel_provedor = self.CelularProv.get()
          direccion = self.DireccionProvedor.get()
            

          solicitud.ingresarCLientes( nombre_provedor,cel_provedor, direccion)

          messagebox.showinfo("Informacion","Los datos fueron guardados")

          self.actualizartreeProvedor() 
            
            
                #limpiamos los campos
          self.NomProvedorEntry.delete(0, END)
          self.CelularProv.delete(0, END)
          self.DireccionProvedor.delete(0, END)
            

        except ValueError as error:
            print("error al guardar los datos{}".format(error))
    
    def seleccionarRegistro(self,event):
        try: 
        
        #obtener el id del elemento seleccionado 

            itemseleccionado = self.treeProvedor.focus()
            if itemseleccionado:    
                values = self.treeProvedor.item(itemseleccionado)['values']
                #estableces los valores en los wid
                self.idprovedorM.delete(0,END)
                self.idprovedorM.insert(0, values[0])

                self.NomProvedorEntryM.delete(0,END)
                self.NomProvedorEntryM.insert(0, values[1])

                self.CelularProvM.delete(0,END)
                self.CelularProvM.insert(0, values[2])

                self.DireccionProvedorM.delete(0,END)
                self.DireccionProvedorM.insert(0, values[3])   

        except ValueError as error:
            print("error al seleccionar registro{}".format(error))

    def actualizartreeProvedor(self):
        

        try:
            #borrar todos los elementos actuales del Treeview
            self.treeProvedor.delete(*self.treeProvedor.get_children())
            #obtenes los nuevos datos que deceamos mostrar 

            datos= solicitud.mostrarclientes()

            #insertar nuevamente los datos 
            for row in datos:
                self.treeProvedor.insert("","end",values=row)

        except ValueError as error:
            print("error al guardar los datos{}".format(error))

    def buscarProvedor(self,event):
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()
            registros=self.tree.get_children()
            for elementos in registros:
                self.tree.delete(elementos)
            cursor.execute("select * from provedor where nombre_provedor like %s;",(self.Busqueda.get()+'%',))
            miresultado=cursor.fetchall()
            #insertar nuevamente los datos 
            for row in miresultado:
                self.tree.insert("","end",values=row)
            cone.commit()
            cone.close()

            messagebox.showinfo("Informacion","Los datos fueron Buscados")
            
        
        except mysql.connector.Error as error:
            print("Error al mostrar datos {}".format(error))

    def eliminiarProvedor(self):
        try:
            cone = Cconexion.ConexionBasedatos()
            cursor = cone.cursor()

            sql= "delete from provedor where id_provedor=%s;"
        
            valores=(self.idprovedorM.get(),)
            cursor.execute(sql,valores)
            cone.commit()
            print(cursor.rowcount," Registro Eliminado")
            cone.close()
            messagebox.showinfo("Informacion","Los datos fueron Eliminados")

            self.actualizartreeProvedor()
        except mysql.connector.Error as error:
            print("Error de eliminacion {}".format(error))

#========CerrarVentanas=======
    def cerrarlblderecho(self):
        self.frameListaProductos=Label(self.frameRight)
        self.frameListaProductos.grid(row=0,column=0,columnspan=2,sticky=NSEW)
    def cerrarlblvender(self):
        self.frameListaProductos=Label(self.FrameVenta)
        self.frameListaProductos.grid(row=0,column=0,columnspan=2,sticky=NSEW)
    def cerrarlblcentral(self):
        self.frameListaProductos=Label(self.frameCenter)
        self.frameListaProductos.grid(row=0,column=0,columnspan=2,sticky=NSEW)
    def elemProducto(self):

        self.frameListaProductos=LabelFrame(self.frameRight)
        self.frameListaProductos.grid(row=0,column=0,columnspan=2,sticky=NSEW)

        self.lblFrameBotonesListUsu=LabelFrame(self.frameListaProductos)
        self.lblFrameBotonesListUsu.grid(row=0,column=0,sticky=NSEW,padx=10,pady=10)

        NameProdu=ttk.Label(self.lblFrameBotonesListUsu,text="Nombre del Producto")
        NameProdu.grid(row=0,column=0,sticky=NSEW)

        textpro=Entry(self.lblFrameBotonesListUsu)
        textpro.grid(row=0,column=1)

        CantPro=ttk.Label(self.lblFrameBotonesListUsu,text="Cantidad a eliminar")
        CantPro.grid(row=1,column=0,sticky=NSEW)

        textCant=Entry(self.lblFrameBotonesListUsu)
        textCant.grid(row=1,column=1)
        
        PrecioPro=ttk.Label(self.lblFrameBotonesListUsu,text="Precio")
        PrecioPro.grid(row=2,column=0,sticky=NSEW)

        textPre=Entry(self.lblFrameBotonesListUsu)
        textPre.grid(row=2,column=1)


        boton1=Button(self.lblFrameBotonesListUsu,command=self.cerrarlblderecho,text="cerrar",width=11)
        boton1.grid(row=5,column=0)    


    def cerratodo(self):
        self.frameListaProductos=Label(self.frameCenter)
        self.frameListaProductos.grid(row=0,column=0,columnspan=2,sticky=NSEW)

        self.frameListaProductos=Label(self.frameRight)
        self.frameListaProductos.grid(row=0,column=0,columnspan=2,sticky=NSEW)

        self.frameListaProductos=Label(self.FrameVenta)
        self.frameListaProductos.grid(row=0,column=0,columnspan=2,sticky=NSEW)







def main():
    base=interfaz()
    base.title("sistema de ventas")
    base.state('zoomed')
    tb.Style("solar") 
    base.mainloop()

if __name__=='__main__':
    main()