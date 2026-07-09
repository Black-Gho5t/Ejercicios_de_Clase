
def consolaSaludar():
    print("Hola mundo desde la consola")

def ventanaSaludar():
    etiqueta = Label(ventana, text = "Hola mundo, saludo desde ventana")
    etiqueta.pack()
from tkinter import *

ventana = Tk()
ventana.title("Ventana de saludo")

texto = Label(ventana, text = "Hola mundo desde Tkinter")
texto.pack()

boton1 = Button(ventana, text = "Saludar desde consola", command = consolaSaludar)
boton1.pack()
boton2 = Button(ventana, text = "Saludar desde ventana", command = ventanaSaludar)
boton2.pack()