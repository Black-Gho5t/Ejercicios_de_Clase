

figura = input("El area de que figura necesita? (T: triangulo. C: circulo): ")

def operation(a):
    u = a.upper()
    if u == "T":
        print("Ingrese la base del triangulo: ")
        base = int(input())
        print("Ingrese la altura del triangulo: ")
        altura = int(input())
        area = base * altura / 2
        respuesta = print(f"El area del trangulo es de {area}")
    elif u == "C":
        print("Ingrese el radio del circulo: ")
        radio = float(input())
        area = (radio * 3.141592) * 2
        respuesta = print(f"El area del circulo es de {area}")
    else:
        print(f"Solo puede escribir T, t, C, c.")
        print(f"Usted escribio: {a}")
    return respuesta
    

operation(figura)
        