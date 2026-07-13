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
alto_ventana = 950

screen_width = ventana.winfo_screenwidth()
screen_height = ventana.winfo_screenheight()

x = int((screen_width / 2) - (ancho_ventana / 2))
y = int((screen_height / 2) - (alto_ventana / 2))

ventana.geometry(f"{ancho_ventana}x{alto_ventana}+{x}+{y}")
ventana.title("Numeros")
x_fija = 100       
inicial = 20    
espaciado = 30

for i in range(30):
    y_dinamica = inicial + (i * espaciado)
    if (i+1) % 3 == 1:
        print("azul",(i+1))
        tk.Label(ventana, text=f"{i+1}", font=("Arial", 11, "bold"), fg="blue").place(x=x_fija, y=y_dinamica)
    elif (i+1) % 3 == 2:
        print("verde",(i+1))
        tk.Label(ventana, text=f"{i+1}", font=("Arial", 11, "bold"), fg="green").place(x=x_fija, y=y_dinamica)
    else:
        print("maroon",(i+1))
        tk.Label(ventana, text=f"{i+1}", font=("Arial", 11, "bold"),fg="maroon").place(x=x_fija, y=y_dinamica)

ventana.mainloop()