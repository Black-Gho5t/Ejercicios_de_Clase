from tkinter import *
from tkinter import messagebox

def saludo():
    messagebox.showinfo("Error", "Error oXXx0000")

ventana = tk()
ventana.title("Una ventana")
ventana.geometry(400,300)

Label(ventana, text="Hola mundo").place(x=200,y=150)

Button(ventana, text="-- UPB --", command= "Formando triunfadores").place(160,270)

Button(ventana, text = "versaludo", command=saludo()).place(160,200)

ventana.mainloop()