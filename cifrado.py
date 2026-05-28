import random
palabras = ["arboles","carro","tamales","pizza","escuela","gato","banco","sabado","oso","dados"]
palabra = random.choice(palabras)
viejas = ["a","e","i","o","u","b","c","d","g","s","t","y","z"]
nuevas = ["@","3","y","0","n","8","(",")","9","5","7","i","2"]
print(f" la cadena es : {palabra}")

for i in range(len(palabra)):
    for j in range(len(viejas)):
        if palabra[i] == viejas[j]:
            palabra = palabra.replace(viejas[j], nuevas[j])

