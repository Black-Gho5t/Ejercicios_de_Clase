# pedra papel o tijera
import random 
opciones = ["piedra", "papel", "tijera"]
puntaje = 0
valor_puntaje = 5
while True:
    pc = opciones.index(random.choice(opciones))
    jugador = input("Elija piedra: 0, papel: 1, tijera: 2")
    # if jugador.isdigit():
        

