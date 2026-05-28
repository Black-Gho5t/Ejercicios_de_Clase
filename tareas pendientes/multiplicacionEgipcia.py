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

def search_positions(lista):
    suma = lista.sum()
    # if (suma - )