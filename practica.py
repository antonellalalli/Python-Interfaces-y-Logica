## Crear 2 listas distintas: prendas de ropa, y sus precios que estan en decimales
#Pedirle al usuario, que ingrese una prenda, y su precio, en un primer boton.

#LA CANTIDAD DE PRENDAS SON 10

#Guardar cada cosa en su lista adecuada
#Crear un segundo boton que permita mostrar las listas
import customtkinter as ctk

app=ctk.CTk()
app.geometry("500x500")
app.title("prueba")
#c&p, determina las posiciones  ANOTAR
pos_x = app.winfo_x() + 150
pos_y = app.winfo_y() + 80 
 #Crea una posicion fija del widget.
posicion_fija = f"+{pos_x}+{pos_y}"


Prendas=[]
Precios=[]

def ingreso_de_datos():

  for i in range():
        prenda=ctk.CTkInputDialog(text="Ingresar prenda")
        prenda.geometry(posicion_fija)
        precio=ctk.CTkInputDialog(text="Ingresar precio")
        precio.geometry(posicion_fija)
        prenda1=str(prenda.get_input())
        Prendas.append(prenda1)
        precio2=precio.get_input()
        preciofloat=float(precio2)
        Precios.append(preciofloat)

def boton2():
    etiqueta_Listas=ctk.CTkLabel(app, text=f"{Prendas}")
    etiqueta_Listas.pack()


boton1=ctk.CTkButton(app, text="Ingreso de datos", command=ingreso_de_datos)
boton1.pack()
botondos=ctk.CTkButton(app, text="Mostrar Lista", command=boton2)    
botondos.pack()


















app.mainloop()