import customtkinter as ctk

#Un curso tiene 20 alumnos. 
#Se le pide al usuario, que de estos 20 alumnos, se ingrese su edad, su estatura y su promedio (ya calculado).
#Crear un primer boton, color rojo, que solicite el ingreso de los datos para cada alumno. Cada dato debe ser guardado en una lista correspondiente 
#Crear un segundo boton que al clikearlo, le muestre al usuario el promedio de edades SUPERIORES a 14 años.
#Crear un tercer boton que al clikearlo, le muestre al usuario el PORCENTAJE de promedios superiores a 9.
#Crear una nueva lista, llamada posiciones donde se guarden LAS EDADES de las personas  que superen en estatura los 1.70 metros.

app = ctk.CTk() 
app.title("Repaso de parcial") 
app.geometry("600x650+100+150") 
pos_x = app.winfo_x() + 150 
pos_y = app.winfo_y() + 150 
pos_fija = f"+{pos_x}+{pos_y}"

Edades=[]
Estatura=[]
Promedios=[]
Posiciones=[]
def boton1():
    global Edades, Estatura, Promedios
    for i in range(20):
        edad=ctk.CTkInputDialog(text=f"ingrese la edad para el alumno {i+1}")
        edad.geometry(pos_fija)
        edad_ingresada=edad.get_input() #Traigo el valor ingresado por el usuario

        if edad_ingresada is None: #Si el usuario no me ingresa nada
            etiqueta_resultado= ctk.CTkLabel(app, text="Carga cancelada.") #Cancelo la carga y muestro un mensaje
            etiqueta_resultado.pack()
            Edades.clear() #Limpio las listas para que no queden datos incompletos
            Estatura.clear()
            Promedios.clear()
            return #freno

        try: #Si el usuario SI ME INGRESO DATOS, TRATO DE CONVERTIRLOS Y GUARDARLOS
            edadint=int(edad_ingresada) #Trato de convertir el valor ingresado a entero
            Edades.append(edadint) #Si se pudo convertir, lo guardo en la lista de edades
        except ValueError: #Si no se pudo convertir, muestro un mensaje de error y limpio las listas
            etiqueta_resultado= ctk.CTkLabel(app, text=f"Valor inválido para la edad en la posición {i+1}.") 
            etiqueta_resultado.pack()
            Edades.clear()
            Estatura.clear()
            Promedios.clear()
            return #freno


        #Hacer lo mismo para estatura y promedio (otras listas)

        estatura=ctk.CTkInputDialog(text=f"ingrese la estatura para el alumno {i+1}")
        estatura.geometry(pos_fija)
        promedio=ctk.CTkInputDialog(text=f"ingrese el promedio para el alumno {i+1}")
        promedio.geometry(pos_fija)  
        Estaturafloat=float(estatura.get_input())
        Estatura.append(Estaturafloat)
        promediofloat=float(promedio.get_input())
        Promedios.append(promediofloat)
        Edades.append(edadint)


def boton2():
    global sum_mas14
    global cont_mas14
    sum_mas14=0
    cont_mas14=0
    for E in Edades:
        if E > 14:
            sum_mas14+=E
            cont_mas14+=1
        prom=sum_mas14/cont_mas14 if cont_mas14 > 0 else 0
        etiqueta=ctk.CTkLabel(app, text=f"El promedio de edades mayores a 14 es: {prom}")
        etiqueta.pack()


def boton3():
    global cont_mas9
    cont_mas9=0
    for p in Promedios:
        if p > 9.00:
            cont_mas9+=1
    porcentaje=(cont_mas9*100)/20
    etiqueta=ctk.CTkLabel(app, text=f"El porcentaje de promedios mayores a 9 es: {porcentaje}")
    etiqueta.pack()


def boton4():
    global Posiciones
    Posiciones=[]
    for i in range(len(Estatura)):
        if Estatura[i] > 1.70:
            Posiciones.append(Edades[i])
    etiqueta=ctk.CTkLabel(app, text=f"Las edades de las personas mayores a 1.70 metros son: {Posiciones}")
    etiqueta.pack()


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
        else:
            etiqueta=ctk.CTkLabel(app, text=f"No hay edades entre 15 y 18")
            etiqueta.pack()

botonuno=ctk.CTkButton(app, text="ingresar datos", command=boton1, fg_color="red")
botonuno.pack(pady=10, padx=10)
botondos=ctk.CTkButton(app, text="promedio de edades mayores a 14", command=boton2)
botondos.pack(pady=10, padx=10)
botontres=ctk.CTkButton(app, text="porcentaje de promedios mayores a 9", command=boton3)
botontres.pack(pady=10, padx=10)
botoncuatro=ctk.CTkButton(app, text="posiciones de personas mayores a 1.70 metros", command=boton4)
botoncuatro.pack(pady=10, padx=10)
botoncinco=ctk.CTkButton(app, text="promedio de edades entre 15 y 18", command=boton5)
botoncinco.pack(pady=10, padx=10)

app.mainloop()