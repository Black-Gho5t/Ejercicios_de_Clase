numero1 = int(input("Ingrese el primer número: "))
numero2 = int (input("Ingrese el segundo numero: "))

resultado = 0
for i in range(numero1):
    resultado += numero2
print(f"{numero1} X {numero2} = {resultado}")
