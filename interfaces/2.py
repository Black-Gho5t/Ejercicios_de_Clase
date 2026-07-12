from tkinter import *
from tkinter import messagebox
from datetime import datetime

#funcion pa mostrar datos
def mostrar_datos():
    # llenar las etiquetas con la informacion 
    ETQmatricula.config(text = "Matricula : " + matricula.get())
    ETQnombre.config(text = "Nombre : " + nombre.get())
    ETQnacimiento.config(text = "anio de nacimiento : " + nacimiento.get())
    try:
        edad = datetime.now().year - int(nacimiento.get())
        if edad <= 0:
            messagebox.showerror("Error", "La edad es muy pequenia")
            ETQedad.config(text="Edad invalida")
        else:
            ETQedad.config(text="Edad : "+ str(edad))
    except ValueError:
        ETQedad.config(text="La edad no se pudo calcular")
        
    ETQcorreo.config(text = "Correo : " + correo.get())
    

def clean():
    matricula.delete(0,END)
    
    # limpiar las etiquetas
    ETQmatricula.config(text="")



ventana = Tk()
ventana.title("Ingresa los datos indicados")
ventana.geometry("400x500")

Label(ventana, text="Datos del estudiante").place(x=100, y=15)


# datos

Label(ventana, text = "Matricula :").place(x=30,y=50)
matricula = Entry(ventana)
matricula.place(x=170,y=50)

Label(ventana, text = "nombre :").place(x=30,y=80)
nombre = Entry(ventana)
nombre.place(x=170,y=80)

Label(ventana, text = "nacimiento :").place(x=30,y=110)
nacimiento = Entry(ventana)
nacimiento.place(x=170,y=110)

Label(ventana, text = "correo :").place(x=30,y=140)
correo = Entry(ventana)
correo.place(x=170,y=140)

#? boton pa enviar datos
Button(ventana,text="Enviar datos", command=mostrar_datos).place(x=50, y=200)

# ? salidas
ETQmatricula = Label(ventana, text="")
ETQmatricula.place(x=30,y=230)
ETQnombre = Label(ventana, text="")
ETQnombre.place(x=30,y=260)
ETQnacimiento = Label(ventana, text="")
ETQnacimiento.place(x=30,y=290)
ETQedad = Label(ventana, text="")
ETQedad.place(x=30,y=320)
ETQcorreo = Label(ventana, text="")
ETQcorreo.place(x=30,y=350)


ventana.mainloop()