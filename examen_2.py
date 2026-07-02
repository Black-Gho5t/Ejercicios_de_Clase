import inquirer

ROJO = '\033[31m'
VERDE = '\033[32m'
AMARILLO = '\033[33m'
AZUL = '\033[34m'
MAGENTA = '\033[35m'
CYAN = '\033[36m'
BLANCO = '\033[37m'
RESET = '\033[0m'

class tienda:
    def __init__(self):
        self.producto = []  # lista para almacenar los nombres


    def agregar_producto(self, clave, nombre, precio, unidades):
        self.producto.append((clave, nombre, precio, unidades))  # agregar un producto como una tupla (clave, nombre, precio, unidades)

    def mostrar_productos(self):
        print("Productos disponibles:")
        for producto in self.producto:
            print(f"Nombre: {AZUL}{producto[1]}{RESET}, Precio: {VERDE}{producto[2]}{RESET}, Unidades: {CYAN}{producto[3]}{RESET}")

    def buscar_producto(self, nombre):
        print(f"\nBuscando el producto {nombre}")
        for producto in self.producto:
            if producto[1] == nombre:
                print("Producto encontrado")
                print(f"Nombre: {AZUL}{producto[1]}{RESET}, Precio: {VERDE}{producto[2]}{RESET}, Unidades: {CYAN}{producto[3]}{RESET}")
                return
        print(f"{ROJO}Producto {nombre} no encontrado.{RESET}")

    def consultar_inventario(self):
        total_productos = 0
        for producto in self.producto:
            print(f"{AZUL}{producto[1]}{RESET}..............................{VERDE}{producto[3]} unidades{RESET}")
            total_productos += producto[3]
        print(f"{MAGENTA}Total de productos:{RESET} {AZUL}{total_productos}{RESET}")
        print()

    def vender_producto(self, nombre, unidades):
        for i, producto in enumerate(self.producto):
            if producto[1] == nombre:
                if producto[3] >= unidades:
                    self.producto[i] = (producto[0], producto[1], producto[2], producto[3] - unidades)
                    precio = 0
                    for j in range(unidades):
                        precio += producto[2]
                    print(f"Total a pagar..................................................... ${precio}")
                    print(f"Se han vendido {unidades} unidades de {nombre}.")
                else:
                    print(f"{ROJO}No hay suficientes unidades de {nombre} para vender.{RESET}")
                return
        print(f"{ROJO}Producto {nombre} no encontrado.{RESET}\n\n")




productos = tienda()
productos.agregar_producto("001", "Manzzzanas", 1.5, 100)
productos.agregar_producto("002", "Fijoles la costenia", 15, 20)

while True:
    # Definimos las opciones del menú
    opciones = [
        "Agregar Producto",
        "Mostrar Productos",
        "Buscar Producto",
        "Consultar Inventario",
        "Vender Producto",
        "Salir"
    ]

    # Configuramos la pregunta tipo Lista (interactiva con flechas)
    cuestionario = [
        inquirer.List(
            'accion',
            message="Selecciona una opción ( ↑ ↓ )",
            choices=opciones,
            carousel=True # Permite volver al inicio al llegar al final
        ),
    ]

    # Lanzamos el menú y guardamos la respuesta
    respuestas = inquirer.prompt(cuestionario)
    action = respuestas['accion']

    # Validación de la opción seleccionada
    print(f"\n{action}")
    print("====================================\n")
    if action == "Agregar Producto":
        pass # Tu código aquí
    elif action == "Mostrar Productos":
        pass # Tu código aquí

    match action:
        case "Agregar Producto":
            numero_de_producto = input("Ingresa la clave de producto: ")
            nombre_de_producto = input("Ingresa el nombre del producto: ")
            precio_de_producto = float(input("Ingresa el precio del producto: "))
            unidades_de_producto = int(input("Ingresa la cantidad de unidades del producto: "))
            productos.agregar_producto(numero_de_producto, nombre_de_producto, precio_de_producto, unidades_de_producto)
        case "Mostrar Productos":
            productos.mostrar_productos()
        case "Buscar Producto":
            nombre = input("Ingresa el nombre del producto a buscar: ")
            productos.buscar_producto(nombre)
        case "Consultar Inventario":
            productos.consultar_inventario()
        case "Vender Producto":
            nombre = input("Ingresa el nombre del producto a vender: ")
            unidades = int(input("Ingresa la cantidad de unidades a vender: "))
            productos.vender_producto(nombre, unidades)
        case "Salir":
            break