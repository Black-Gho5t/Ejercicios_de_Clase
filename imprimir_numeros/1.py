import tkinter as tk
from tkinter import messagebox
import ctypes

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception: 
    try: 
        ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass

class ventana_main:

    def __init__(self):

        self.ventana = tk.Tk()
        self.ventana.title("Punto de venta")
        self.ventana.configure(bg="#2A2A2A")
        # Centrado y dimensiones de la ventana principal.
        self.window_w = 1180
        self.window_h = 720
        self.screen_w = self.ventana.winfo_screenwidth()
        self.screen_h = self.ventana.winfo_screenheight()
        self.x = int((self.screen_w / 2) - (self.window_w / 2))
        self.y = int((self.screen_h / 2) - (self.window_h / 2))
        self.cant_var = tk.IntVar(value=1)

        self.ventana.geometry(f"{self.window_w}x{self.window_h}+{self.x}+{self.y}")

        # Panel izquierdo: formulario de captura.
        self.frame_form = tk.Frame(self.ventana, bg="#2F2F2F", bd=0)
        self.frame_form.place(x=40, y=45, width=500, height=620)

        # Limites del bloque de captura para conservar margen derecho.
        self.input_x = 185
        self.input_w = 250
        tk.Frame(self.frame_form, bg="#4A4A4A").place(x=450, y=95, width=2, height=220)

        tk.Label(
            self.frame_form,
            text="Datos de producto",
            fg="white",
            bg="#2F2F2F",
            font=("Segoe UI", 16, "bold")
        ).place(x=28, y=30)

        tk.Label(
            self.frame_form,
            text="Clave",
            fg="white",
            bg="#2F2F2F",
            font=("Arial", 12)
        ).place(x=34, y=110)
        self.clave = tk.Entry(self.frame_form, font=("Arial", 12))
        self.clave.place(x=self.input_x, y=110, width=self.input_w)

        tk.Label(
            self.frame_form,
            text="Nombre",
            fg="white",
            bg="#2F2F2F",
            font=("Arial", 12)
        ).place(x=34, y=165)
        self.nombre = tk.Entry(self.frame_form, font=("Arial", 12))
        self.nombre.place(x=self.input_x, y=165, width=self.input_w)

        tk.Label(
            self.frame_form,
            text="Cantidad",
            fg="white",
            bg="#2F2F2F",
            font=("Arial", 12)
        ).place(x=34, y=220)
        self.cantidad = tk.Spinbox(
            self.frame_form,
            from_=1,
            to=100,
            increment=1,
            textvariable = self.cant_var,
            width=8,
            font=("Arial", 12),
            bg="#3D3D3D",
            fg="white",
            buttonbackground="#4D4D4D",
            bd=1,
            relief="solid"
        )
        self.cantidad.place(x=self.input_x, y=220, width=150)

        tk.Label(
            self.frame_form,
            text="Precio",
            fg="white",
            bg="#2F2F2F",
            font=("Arial", 12)
        ).place(x=34, y=275)
        self.precio = tk.Entry(self.frame_form, font=("Arial", 12))
        self.precio.place(x=self.input_x, y=275, width=self.input_w)

        self.boton_calcular = tk.Button(
            self.frame_form,
            text="Calcular total",
            font=("Segoe UI", 11, "bold"),
            bg="#595959",
            fg="white",
            activebackground="#707070",
            activeforeground="white",
            width=17,
            bd=0,
            command=self.calcular_total
        )
        self.boton_calcular.place(x=45, y=370)

        self.boton_nueva = tk.Button(
            self.frame_form,
            text="Nueva compra",
            font=("Segoe UI", 11, "bold"),
            bg="#7A7A7A",
            fg="white",
            activebackground="#919191",
            activeforeground="white",
            width=17,
            bd=0,
            command=self.nueva_compra
        )
        self.boton_nueva.place(x=265, y=370)

        # Panel derecho: ticket de compra en un tono más claro.
        self.frame_ticket = tk.Frame(self.ventana, bg="#414141", bd=0)
        self.frame_ticket.place(x=575, y=45, width=560, height=620)

        self.ticket_width = 40




        self.ticket_text = tk.StringVar(value="Ingresa los datos y presiona 'Calcular total'.")
        tk.Label(
            self.frame_ticket,
            textvariable=self.ticket_text,
            bg="#414141",
            fg="#FFFFFF",
            justify="left",
            anchor="nw",
            font=("Consolas", 11),
            padx=20,
            pady=15
        ).pack(fill="both", expand=True)

    def linea_tienda(self, concepto, valor, ancho=None):
        if ancho is None:
            ancho = self.ticket_width

        # Recorte controlado para que nunca se salga del panel.
        valor = str(valor)
        max_valor = max(8, ancho // 2)
        if len(valor) > max_valor:
            valor = valor[:max_valor - 3] + "..."

        texto_izq = f"{concepto} "
        texto_der = f" {valor}"
        puntos = max(2, ancho - len(texto_izq) - len(texto_der))
        return f"{texto_izq}{'.' * puntos}{texto_der}"

    def calcular_total(self):
        clave = self.clave.get().strip()
        nombre = self.nombre.get().strip()
        precio_str = self.precio.get().strip()

        if not clave or not nombre or not precio_str:
            messagebox.showwarning("Campos incompletos", "Completa todos los datos del producto.")
            return

        try:
            cantidad = int(self.cantidad.get())
            precio = float(precio_str)
            if precio < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Dato invalido", "Cantidad o precio no son validos.")
            return

        subtotal = cantidad * precio
        iva = subtotal * 0.16
        total = subtotal + iva

        ticket = [
            self.linea_tienda("Clave", clave),
            self.linea_tienda("Producto", nombre),
            self.linea_tienda("Cantidad", str(cantidad)),
            self.linea_tienda("Precio", f"${precio:,.2f}"),
            "-" * self.ticket_width,
            self.linea_tienda("Subtotal", f"${subtotal:,.2f}"),
            self.linea_tienda("IVA 16%", f"${iva:,.2f}"),
            self.linea_tienda("Total", f"${total:,.2f}"),
        ]

        self.ticket_text.set("\n".join(ticket))

    def nueva_compra(self):
        self.clave.delete(0, tk.END)
        self.nombre.delete(0, tk.END)
        self.precio.delete(0, tk.END)
        self.cant_var.set(1)
        self.ticket_text.set("Ingresa los datos y presiona 'Calcular total'.")

    def window(self):
        self.ventana.mainloop()


main = ventana_main()

main.window()