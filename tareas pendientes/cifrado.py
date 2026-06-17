import random

palabras = [
    "ornitorrinco",
    "australopitecus",
    "electrocardiograma",
    "asincronia",
    "Hipopotomonstrosesquipedaliofobia",# miedo a las palabras muy largas
    "Otorrinolaringologo",
    "gusano",
    "paralelepipedo",
    "constantinopolitano",
    "superflueo"
]

palabra = random.choice(palabras)
print("Palabra original:", palabra)

originales = [
    "a", "e", "i", "o", "u",
    "b", "c", "d", "g", "s",
    "t", "y", "z"
]
cambios = [
    "@", "3", "Y", "0", "n",
    "8", "(", ")", "9", "5",
    "7", "i", "2"
]
cifrada = ""

for letra in palabra:

    encontrada = False
    for i in range(len(originales)):

        if letra == originales[i]:
            cifrada += cambios[i]
            encontrada = True
    if encontrada == False:
        cifrada += letra

print("Palabra cifrada:", cifrada)