import customtkinter as ctk

app = ctk.CTk() 
app.title("Repaso de parcial") 
app.geometry("800x600") 
pos_x = app.winfo_x() + 150
pos_y = app.winfo_y() + 80 
 #Crea una posicion fija del widget.
posicion_fija = f"+{pos_x}+{pos_y}"


def IngresoDeVentas():
    global MontoFinal
    global TotalClientes
    MontoFinal=0
    TotalClientes=0
    clientesInputDialog=ctk.CTkInputDialog(text="hay clientes si, no=x")
    clientesInputDialog.geometry(posicion_fija)
    datoingresado=clientesInputDialog.get_input()
    while(datoingresado !="x"):
        totaldelcliente=0
        TotalClientes+=1
        productoInputDialog=ctk.CTkInputDialog(text="ingresar si compraron producto si=1, no=0")
        productoInputDialog.geometry(posicion_fija)
        productoingresado=productoInputDialog.get_input()

        if productoingresado is None:
            etiqueta_resultado=ctk.CTkLabel(app, text="Se acabo el ingreso de productos")
            etiqueta_resultado.pack()

        while (productoingresado !=0 ):
            codigoInputDialog=ctk.CTkInputDialog(text="ingresar codigo del producto")
            codigoInputDialog.geometry(posicion_fija)
            codigoIngresado=codigoInputDialog.get_input()

            if codigoIngresado is None:
                etiqueta_resultado=ctk.CTkLabel(app, text="No se ingreso codigo del producto")
                etiqueta_resultado.pack()
                return

            cantidadInputDialog=ctk.CTkInputDialog(text="ingresar cantidad de productos")
            cantidadInputDialog.geometry(posicion_fija)
            cantidadIngresada=cantidadInputDialog.get_input()#Traerme el dato en crudo sin convertirlo

            if cantidadIngresada is None:
                etiqueta_resultado=ctk.CTkLabel(app, text="No se ingreso cantidad")
                etiqueta_resultado.pack()
                return


            cantidadIngresadaInt=int(cantidadIngresada)

            etiqueta_resultado=ctk.CTkLabel(app, text="Cantidad no valida")


            precioInputDialog=ctk.CTkInputDialog(text="ingresar precio")
            precioInputDialog.geometry(posicion_fija)
            precioIngresado=precioInputDialog.get_input()

            if precioIngresado is None:
                etiqueta_resultado=ctk.CTkLabel(app, text="no se ingreso el precio")
                etiqueta_resultado.pack()
                return

            precioIngresadoInt=int(precioIngresado)
            etiqueta_resultado=ctk.CTkLabel(app, text="precio no valido")
            etiqueta_resultado.pack()

            totaldelcliente+=cantidadIngresadaInt*precioIngresadoInt
            productoInputDialog=ctk.CTkInputDialog(text="ingresar si compraron producto si=1, no=0")

        MontoFinal+=totaldelcliente # va afuera para que no se sumen productos mas de una vez
        print(f"el precio final para el cliente es: {totaldelcliente}")
        ClientesInputDialog=ctk.CTk(text="hay otro cliente si, no=x: ")
        ClientesInputDialog.geometry(posicion_fija)

def totaldeclientes():
    totaldelcliente=ctk.CTkLabel(app, text=f"Clientes ingresados: {TotalClientes}")
    totaldelcliente.pack()

def  MontofinalHOY():
    Montofinaletiqueta=ctk.CTkLabel(app, text=f"monto final: {MontoFinal}")
    Montofinaletiqueta.pack()



ventas=ctk.CTkButton(app, text="Ingresar ventas", command=IngresoDeVentas) # Este boton ejecuta la funcion de comenzar a ingresar las ventas
ventas.pack()

producto=ctk.CTkButton(app, text="Mostrar cantidad de clientes", command=totaldeclientes)
producto.pack()

botonMontoFinal=ctk.CTkButton(app, text="monto final del dia de hoy", command=MontofinalHOY)
botonMontoFinal.pack()









app.mainloop()

        




