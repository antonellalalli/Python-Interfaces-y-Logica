import customtkinter as ctk

app=ctk.CTk()
app.geometry("500x500")
app.title("prueba")
#c&p, determina las posiciones  ANOTAR
pos_x = app.winfo_x() + 150
pos_y = app.winfo_y() + 80 
 #Crea una posicion fija del widget.
posicion_fija = f"+{pos_x}+{pos_y}"

estaturas=[]
edades=[]

etiqueta_estatura=ctk.CTkLabel(app, text="Clikee el boton Ingreso de datos para ingresar edad y estatura de cada alumno")
etiqueta_estatura.pack()

def boton1():

   for i in range(20): #Por que el for no anda si esta bien indentado
     estatura=ctk.CTkInputDialog(text="Ingresar estatura", title="INGRESO DE DATOS")
     estatura.geometry(posicion_fija)
     edad=ctk.CTkInputDialog(text="Ingresar edad")
     edad.geometry(posicion_fija)
     estaturatraida=estatura.get_input()
     estaturaint=int(estatura)
     estaturas.append(estaturaint)
     edad_usuario=edad.get_input()
     edades.append(edad_usuario)

boton=ctk.CTkButton(app, text="Ingreso de datos", command=boton1)
boton.pack()

def boton2():
    sum_edades=0
     #Este cuando se toca el boton no se muestra la etiqueta, suponemos que es por el for.
    for edad in edades:
        if edad > 14:
            sum_edades+=edad
        prom=sum_edades/20
        etiqueta_prom=ctk.CTkLabel(app, text=f"promedio{prom}", fg_color="green")
        etiqueta_prom.pack(expand="true", fill="both")


def boton3():
        contmasde9=0    
        #FALTO FOR DE 20 ALUMNOS
        promedio=ctk.CTkInputDialog(text="Ingresar Promedio")
        promedio.geometry(posicion_fija)
        promfloat=float(promedio.get_input())
        if promfloat > 9:
            contmasde9+=1
        porcentaje=(20*contmasde9)/100
        etiqueta_porcentaje=ctk.CTkLabel(app, text=f"porcentaje{porcentaje}")
        etiqueta_porcentaje.pack()



posiciones=[]

def boton4():
    for E in estaturas:
        if E > 170:
            edad1=edades[E] #Por que no deja usar este indice,  como seria la forma correcta de usarlo y cual es el problema
            posiciones.append(edad1)


    etiqueta_E=ctk.CTkLabel(app, text=f"Posiciones{posiciones}")
    etiqueta_E.pack()
botonuno=ctk.CTkButton(app, text="Mostrar promedio de edades", command=boton2)
botonuno.pack()
botondos=ctk.CTkButton(app, text="Mostrar porcentaje de promedios mayores a 9", command=boton3)
botondos.pack()
botontres=ctk.CTkButton(app, text="Mostrar edades de personas que miden +1.70", command=boton4)
botontres.pack()







app.mainloop()