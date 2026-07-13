import tkinter as tk
import ctypes

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception: 
    try: 
        ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass


ventana = tk.Tk()
ancho_ventana = 250
alto_ventana = 400

screen_width = ventana.winfo_screenwidth()
screen_height = ventana.winfo_screenheight()

x = int((screen_width / 2) - (ancho_ventana / 2))
y = int((screen_height / 2) - (alto_ventana / 2))

ventana.geometry(f"{ancho_ventana}x{alto_ventana}+{x}+{y}")
ventana.title("Numeros del 1 - 10")
x_fija = 100       
inicial = 30    
espaciado = 30

for i in range(10):
    y_dinamica = inicial + (i * espaciado)
    tk.Label(ventana, text=f"{i+1}", font=("Arial", 12)).place(x=x_fija, y=y_dinamica)

ventana.mainloop()