n1 = int(input("Ingrese el primer numero: "))
n2 = int(input("Ingrese el segundo numero: "))

indiceLista = [1]
factorLista = [n2]

while indiceLista[-1] <= n2:
    indiceLista.append(indiceLista[-1]*2)
    factorLista.append(factorLista[-1]*2)
    if (indiceLista[-1] * 2) > n1:
        break

print(indiceLista)
print(factorLista)

def encontrar(lista, objetivo):
    mejor = []

    def buscar(i, suma, usados):
        nonlocal mejor

        if suma == objetivo and len(usados) > len(mejor):
            mejor = usados[:]
        if suma >= objetivo or i >= len(lista):
            return

        buscar(i + 1, suma + lista[i], usados + [i])
        buscar(i + 1, suma, usados)

    buscar(0, 0, [])
    return mejor

print(encontrar(indiceLista, n1))

posiciones = encontrar(indiceLista, n1)
RFinal = 0
for i in posiciones:
    RFinal += factorLista[i]
print(RFinal)