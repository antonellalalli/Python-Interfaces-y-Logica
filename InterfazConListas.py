import customtkinter as Ctk


#--------------------Primer paso: Crear la aplicacion -------------
app = Ctk.CTk()
app.title("Primera Interfaz")
 #Tamaño, utiliza geometry que es otra manera de acomodar las cosas.
app.geometry("600x450+100+200") 
#Ubicacion ya dada por el profesor.
#c&p, determina las posiciones
pos_x = app.winfo_x() + 150
pos_y = app.winfo_y() + 80 
 #Crea una posicion fija del widget.
posicion_fija = f"+{pos_x}+{pos_y}"

Promedios=[]

def IngresoDeDatos():
   
     #Contador que cuenta los alumnos que tienen promedio mayor a 7

     #Contador que cuenta los alumnos que tienen promedio menor a 7
    Promedios.clear()

    app.update()
    for i in range(5):
        #Aca el usuario va a ingresar los datos de a un alumno, 20 veces- Es decir, ingrea las 5 notas del primer alumno, se calcula su promedio, se muestra, y pasa al siguiente alumno.

        suma_alumno=0 #Es el acumulador/sumador que guarda la suma de las 5 notas del alumno, para despues calcular su promedio.

        contadorCONDICION=0 #Es el contador que va a ir desde 0 a 5, para saber cuando cortar la iteracion durante el while. Cuando el contador llega a 5, frena el while-
        while contadorCONDICION <5: #Se pone solo <, porque la cantidad de notas es 5, si ponemos <= desde 0 a 5 habria 6 notas.

            #El usuario debe ingresar las notas
            ingresoNota = Ctk.CTkInputDialog(text=f"Ingrese la nota {contadorCONDICION+1}", title="Ingreso de notas")
            ingresoNota.geometry(posicion_fija) #centrar ventana emergente

            #Se trae el dato que ingreso el usuario y lo guarda en una variable llamada notaIngresada
            notaIngresada=ingresoNota.get_input()
            contadorCONDICION+=1

            #SINTAXIS QUE HAY QUE ENTENDER
            try:
               #Aca trata de convertir la nota Ingresada en un tipo de dato float.
               notaIngresadaenFLOAT=float(notaIngresada)
               if notaIngresadaenFLOAT > 0 and notaIngresadaenFLOAT <= 10: #Aca valida que cada nota ingrsada sea correcta
                suma_alumno+=notaIngresadaenFLOAT
               else: continue #Le pone el continue para que si el rango de nota no es valido, el programa siga corriendo. 

            except ValueError:
               continue

        
            promedio = suma_alumno/5 #promedio por alumno



           
        etiqueta=Ctk.CTkLabel(app,text=f"promedio del alumno {i}:  {promedio}")
        etiqueta.pack()
        Promedios.append(promedio)


boton5=Ctk.CTkButton(app, text="Ingresar alumnos", command=IngresoDeDatos,bg_color="green", fg_color="green", hover_color="#22c55e" , )
boton5.pack(pady=20, padx=20)

def promedio_general():
    suma_general=0 #El sumador/acumulador que va a guardar la suma total de los promedios de los 20 alumnos

    for prom in Promedios:
        suma_general+= prom
        promedio_general= suma_general/20
    etiqueta_prom_general=Ctk.CTkLabel(app, text=f"Promedio general{promedio_general}")
    etiqueta_prom_general.pack()

boton6=Ctk.CTkButton(app, text="Mostrar promedio general", command=promedio_general)
boton6.pack()

def porcentaje_aprobados():
    cant_aprobados=0 
    cant_desaprobados=0
    for pos in Promedios:
         if pos >= 7:
             cant_aprobados+=1
         else:
            cant_desaprobados+=1
    porcentajeap=(cant_aprobados*100)/20   
    etiqueta_porcentaje=Ctk.CTkLabel(app, text=f"Porcentaje general de aprobados: {porcentajeap}")
    etiqueta_porcentaje.pack()

    etiqueta_desap=Ctk.CTkLabel(app, text=f"desaprobados: {cant_desaprobados}")
    etiqueta_desap.pack()

    etiqueta_ap=Ctk.CTkLabel(app, text=f"aprobados: {cant_aprobados}")
    etiqueta_ap.pack()

boton_porcetaje=Ctk.CTkButton(app, text="Mostrar porcentaje", command=porcentaje_aprobados)
boton_porcetaje.pack()
app.mainloop()