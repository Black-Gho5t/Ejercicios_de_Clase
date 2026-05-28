numero1 = int(input("Ingrese el primer número: "))
numero2 = int(input("Ingrese el segundo número: "))

indice = 0
resultado = 0

operador = numero1 if numero1 < numero2 else numero2
indice = numero1 if numero1 > numero2 else numero2

while indice >= 0:
    indice -=operador
    resultado += 1
    if (indice - operador) < 0:
        break

print(f"El resultado es: {resultado}")
print(f"El residuo es: {indice}")
