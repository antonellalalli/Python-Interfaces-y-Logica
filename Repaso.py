import customtkinter as ctk

#Un curso tiene 20 alumnos. 
#Se le pide al usuario, que de estos 20 alumnos, se ingrese su edad, su estatura y su promedio (ya calculado).
#Crear un primer boton, color rojo, que solicite el ingreso de los datos para cada alumno. Cada dato debe ser guardado en una lista correspondiente 
#Crear un segundo boton que al clikearlo, le muestre al usuario el promedio de edades SUPERIORES a 14 años.
#Crear un tercer boton que al clikearlo, le muestre al usuario el PORCENTAJE de promedios superiores a 9.
#Crear una nueva lista, llamada posiciones donde se guarden LAS EDADES de las personas  que superen en estatura los 1.70 metros.

app = ctk.CTk() 
app.title("Repaso de parcial") 
app.geometry("800x600") 
pos_x = app.winfo_x() + 150
pos_y = app.winfo_y() + 80 
 #Crea una posicion fija del widget.
posicion_fija = f"+{pos_x}+{pos_y}"

etiqueta_bienvenida=ctk.CTkLabel(app, text="Bienvenido al programa de alumnos. \n Comience ingresando los datos de los alumnos: edad, estatura y promedio.", font=("Helvetica",18, "bold") )
etiqueta_bienvenida.pack(pady=20, padx=20)

Edades=[]
Estatura=[]
Promedios=[]
Posiciones=[]
def boton1():
    global Edades, Estatura, Promedios
    for i in range(5):
        edad=ctk.CTkInputDialog(text=f"Ingrese edad para el alumno {i+1}")
        edad.geometry(posicion_fija)
        edad_ingresada= edad.get_input()

        if edad_ingresada is None:
            etiqueta_resultado=ctk.CTkLabel(app, text=f"No se ingreso edad para el alumno {i+1}")
            etiqueta_resultado.pack()
            Edades.clear()
            Estatura.clear()
            Promedios.clear()
            return

        try:
            edadint=int(edad_ingresada)
            Edades.append(edadint)
        except ValueError:
            etiqueta_resultado.configure(text="La edad ingresada no es valida")
            Edades.clear()
            Estatura.clear()
            Promedios.clear()
            return

        estatura=ctk.CTkInputDialog(text=f"Ingrese la estatura para el alumno {i+1} \n Recuerde ingresarla con . Ejemplo: 1.50")
        estatura.geometry(posicion_fija)
        estatura_ingresada=estatura.get_input()
        if estatura_ingresada is None:
            etiqueta_resultado.configure(text=f"No se ingreso estatura para el alumno {i+1}")
            Edades.clear()
            Estatura.clear()
            Promedios.clear()
            return

        try:
            estaturafloat=float(estatura_ingresada)
            Estatura.append(estaturafloat)
        except ValueError:
            etiqueta_resultado.configure(text="Estatura ingresada no valida")
            Edades.clear()
            Estatura.clear()
            Promedios.clear()
            return


        promedio=ctk.CTkInputDialog(text=f"Ingrese el promedio para el alumno {i+1}")
        promedio.geometry(posicion_fija)
        promedio_ingresado=promedio.get_input()
        if promedio_ingresado is None:
            etiqueta_resultado.configure(text=f"No se ingreso promedio para el alumno {i+1}")
            Edades.clear()
            Estatura.clear()
            Promedios.clear()
            return

        try:
            promediofloat=float(promedio_ingresado)
            Promedios.append(promediofloat)
        except ValueError:
            etiqueta_resultado.configure(text="Promedio ingresado invalido")
            Edades.clear()
            Estatura.clear()
            Promedios.clear()
            return


def boton2():
    global sum_mas14
    global cont_mas14
    sum_mas14=0
    cont_mas14=0
    for E in Edades:
        if E > 14:
            sum_mas14+=E
            cont_mas14+=1

    if cont_mas14 > 0:
        prom=cont_mas14/sum_mas14
    else:
        etiqueta=ctk.CTkLabel(app, text="No hay personas mayores a 14 años")
        etiqueta.pack()
            
    promedio=ctk.CTkLabel(app, text=f"El promedio de eddades mayores a 14 es: {prom}")
    promedio.pack()


def boton3():
    global cont_mas9
    cont_mas9=0
    for p in Promedios:
        if p > 9:
            cont_mas9+=1
    porcentaje=(cont_mas9*5)/100
    etiqueta=ctk.CTkLabel(app, text=f"El porcentaje de promedios mayores a 9 es: {porcentaje}")
    etiqueta.pack()


def boton4():
    global Posiciones
    Posiciones=[]
    for i in range(len(Estatura)):
        if Estatura[i] > 1.70:
            Posiciones.append(Edades[i])

    etiqueta_posiciones=ctk.CTkLabel(app, text=f"Edades de personas con estatura +1.70: {Posiciones}")
    etiqueta_posiciones.pack()


def boton5():
    sum_15_18=0
    cont_15_18=0    
    for E in Edades:
        if E >= 15 and E <=18:
            sum_15_18+=E
            cont_15_18+=1
    if cont_15_18 > 0:
        prom_15_18=sum_15_18/cont_15_18
        etiqueta=ctk.CTkLabel(app, text=f"El promedio de edades entre 15 y 18 es: {prom_15_18}")
        etiqueta.pack()

botonuno=ctk.CTkButton(app, text="ingresar datos", command=boton1, hover_color="darkblue")
botonuno.pack(pady=10, padx=10)
botondos=ctk.CTkButton(app, text="promedio de edades mayores a 14", command=boton2, hover_color="darkblue")
botondos.pack(pady=10, padx=10)
botontres=ctk.CTkButton(app, text="porcentaje de promedios mayores a 9", command=boton3, hover_color="darkblue")
botontres.pack(pady=10, padx=10)
botoncuatro=ctk.CTkButton(app, text="posiciones de personas mayores a 1.70 metros", command=boton4, hover_color="darkblue")
botoncuatro.pack(pady=10, padx=10)
botoncinco=ctk.CTkButton(app, text="promedio de edades entre 15 y 18", command=boton5, hover_color="darkblue")
botoncinco.pack(pady=10, padx=10)
botonSalir=ctk.CTkButton(app, text="Salir", command=app.destroy, fg_color="red", hover_color="#B71C1C")
botonSalir.pack(pady=20, padx=20)

app.mainloop()