colores = ["rojo","azul","verde"]

colores.append("amarillo")

print(colores)

colores.append("Rojo")
colores.append("Magenta")
colores.append("Cian")
colores.append("Cafe")

print(colores)

print(f"La lista de colores tiene, {len(colores)}, Elementos")
colores.remove("rojo")

print(colores[0])
print(colores[3])

print("\n\nUsando for \n=========================================")

for i in colores:
    print(i)

cadena = "Hola mundo"
print(cadena[3])
print(cadena[cadena.index("a")])