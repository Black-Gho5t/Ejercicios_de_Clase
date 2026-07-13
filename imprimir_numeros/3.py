# import tkinter as tk
from tkinter import *
from tkinter import messagebox
import ctypes

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception: 
    try: 
        ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass

def mostrar_numeros():
    limpiar_pantalla()
    
    try:
        n = int(entrada_numero.get())
        if not (1 <= n <= 20):
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Por favor, ingresa un número entero entre 1 y 20.")
        return

    x_fija = 160        # Centrado horizontal aproximado
    y_inicial = 130   
    espaciado = 25     # Distancia entre cada número

    for i in range(n):
        y_dinamica = y_inicial + (i * espaciado)
        lbl = Label(ventana, text=f"{i+1}", font=("Arial", 11))
        lbl.place(x=x_fija, y=y_dinamica)
        
        lista_etiquetas.append(lbl)

def limpiar_pantalla():
    for lbl in lista_etiquetas:
        lbl.destroy()
    lista_etiquetas.clear()

def reiniciar_todo():
    limpiar_pantalla()
    entrada_numero.delete(0, END)

ventana = Tk()
ancho_ventana = 350
alto_ventana = 670

screen_width = ventana.winfo_screenwidth()
screen_height = ventana.winfo_screenheight()

x = int((screen_width / 2) - (ancho_ventana / 2))
y = int((screen_height / 2) - (alto_ventana / 2))

ventana.geometry(f"{ancho_ventana}x{alto_ventana}+{x}+{y}")
ventana.title("Numeros")

lista_etiquetas = []

lbl_instruccion = Label(ventana, text="Ingresar:", font=("Arial", 10, "bold"))
lbl_instruccion.place(x=40, y=25)

# Caja de texto para ingresar el número
entrada_numero = Entry(ventana, font=("Arial", 11), width=8, justify="center")
entrada_numero.place(x=180, y=25)

# Boton Mostrar
btn_mostrar = Button(ventana, text="Mostrar", command=mostrar_numeros, font=("Arial", 10, "bold"))
btn_mostrar.place(x=30, y=75, width=135, height=35)

# Boton Reiniciar
btn_reiniciar = Button(ventana, text="Reiniciar", command=reiniciar_todo, font=("Arial", 10, "bold"))
btn_reiniciar.place(x=185, y=75, width=135, height=35)

ventana.mainloop()