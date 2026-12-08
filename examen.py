#1. Importar la libreria
import customtkinter as ctk

#2. Creacion de la interfaz
app = ctk.CTk() 
app.title("Repaso de parcial") 
app.geometry("800x600") 
pos_x = app.winfo_x() + 150
pos_y = app.winfo_y() + 80 
posicion_fija = f"+{pos_x}+{pos_y}"

documentos=[]
promedios=[]

def ingresoDeDatos ():
    global documentos, promedios
    for i in range (3):
        documento=ctk.CTkInputDialog(text="ingresar numero de documento")
        documento.geometry(posicion_fija)
        documentoingresado=documento.get_input()
        if documentoingresado is None:
            etiqueta_documento=ctk.CTkLabel(app, text="no se ingreso ningun  documento")
            etiqueta_documento.pack()
        try:
            documentos.append(documentoingresado)
        except ValueError:
            etiqueta_resultado=ctk.CTkLabel(app, text="documento no valido")
            etiqueta_resultado.pack()
            documentos.clear()
            promedios.clear()
            return

        promedio=ctk.CTkInputDialog(text="ingresar promedio")
        promedio.geometry(posicion_fija)
        promedioIngresado=promedio.get_input()
        if promedioIngresado is None:
            etiquta_promedio=ctk.CTkLabel(app, text="no se ingreso ningun promedio")
            etiquta_promedio.pack()
        try:
            promedioConvertido=float(promedioIngresado)
            promedios.append(promedioConvertido)
        except ValueError:
            etiqueta_prom=ctk.CTkLabel(app, text="promedio no valido")
            etiqueta_prom.pack()
            documentos.clear()
            promedios.clear()
            return

        #DEBUGEAR opcional. Permite ver los datos por consola para ver que esten bien
    print(documentos)
    print(promedios)

botoningreso=ctk.CTkButton(app, text="ingreso de datos", command=ingresoDeDatos, fg_color="blue")
botoningreso.pack(padx=10, pady=10)


def promedioDePromedio():
    sumador=0
    contador=0
    for promedio in promedios:
        if promedio > 7.00:
            sumador+=promedio
            contador+=1


    #VERIFICACION SI EL CONTADOR ES MAYOR A CERO, PARA SABER QUE HAY ALUMNOS Y NO HACER UN PROMEDIO DIVIDIDO POR CERO PORQUE SALE ERROR.
    if contador > 0:
        prom=sumador/contador
        etiqueta_promResultado=ctk.CTkLabel(app, text=f"promedio de los promedio{prom}")
    else: 

        etiqueta_sincontador=ctk.CTkLabel(app, text="No hay alumnos con mas de 7 de promedio")
        etiqueta_sincontador.pack()
    etiqueta_contador=ctk.CTkLabel(app, text=f"Cantidad de alumnos con +7: {contador}")
    etiqueta_contador.pack()
    etiqueta_promResultado.pack()

promedioBoton=ctk.CTkButton(app, text="ver promedio de promedios >7", command=promedioDePromedio, fg_color="red")
promedioBoton.pack(pady=10, padx=10)


def mayorMenor ():
    mayor=float()
    menor=float()
    posicionmayor=int()
    posicionmenor=int()

    for i in range(len(promedios)):
        if i==0:
            mayor=promedios[i]
            menor=promedios[i]
        if promedios[i]>mayor:
            mayor=promedios[i]
            posicionmayor=i
        elif promedios[i]<menor:
            menor=promedios[i]
            posicionmenor=i
    etiqueta_mayor=ctk.CTkLabel(app, text=f"menor promedio {menor}, posicion: {posicionmenor} \n mayor promedio {mayor}, posicion:{posicionmayor}")
    etiqueta_mayor.pack()

botonMayoryMenor=ctk.CTkButton(app, text="mayor y menor promedios", command=mayorMenor, fg_color="green")
botonMayoryMenor.pack(padx=10, pady=10)





        


    
    













#NO OLVIDAR
app.mainloop()