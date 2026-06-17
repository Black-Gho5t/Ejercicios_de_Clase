import random

ganado_usr = 0
ganados_pc = 0
empates = 0
nombre = input("Ingresa tu nombre: ")
# continuar jugando
continuar = "s"

while continuar.lower() == "s":

    print("\nOpciones:")
    print("p = Piedra")
    print("l = Papel")
    print("t = Tijera")

    usr = input("Elige una opción: ").lower()

    while usr != "p" and usr != "l" and usr != "t":
        usr = input("Opción inválida. Intenta de nuevo: ").lower()

    # pciones pc
    opciones = ["p", "l", "t"]
    computadora = random.choice(opciones)

    #texto completo
    if usr == "p":
        texto_usuario = "Piedra"
    elif usr == "l":
        texto_usuario = "Papel"
    else:
        texto_usuario = "Tijera"

    if computadora == "p":
        texto_computadora = "Piedra"
    elif computadora == "l":
        texto_computadora = "Papel"
    else:
        texto_computadora = "Tijera"

    print("\nResultado:")
    print(nombre, ":", texto_usuario)
    print("Computadora :", texto_computadora)

    # Determinar ganador
    if usr == computadora:
        print("Empate")
        empates += 1

    elif (usr == "p" and computadora == "t") or \
        (usr == "l" and computadora == "p") or \
        (usr == "t" and computadora == "l"):

        print("Tu ganas")
        ganado_usr += 1

    else:
        print("La computadora gano")
        ganados_pc += 1

    # Preguntar si desea continuar
    continuar = input("\nDeseas volver a jugar? (s/n): ")

# Mostrar score final
print("\n===== SCORE FINAL =====")
print(nombre, "gano:", ganado_usr)
print("Computadora gano:", ganados_pc)
print("Empates:", empates)
print("Gracias por jugar")