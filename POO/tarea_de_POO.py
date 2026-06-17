class Car():
    # atributos
    brand = "Ferrari"
    model = "F80"
    color = "Rosso Corsa"
    status = "Estacionado"
    speed = 0

    # metodos
    def advance(self):
        self.status = "Avanzando..."
    def stop(self):
        self.status =  "Detenido"
    def turn_to_the_left(self):
        print("Girando a la izquierda...")
    def turn_to_the_rigth(self):
        print("Girando a la derecha...")
    def speed_up(self):
        if self.status == "Avanzando...":
            if self.speed <= 140 or ((self.speed + 10) > 140):
                self.speed += 10
                print(f"Velocidad: {self.speed}km/h")
            else:
                print(f"Ha alcanzado la velocidad maxima: {self.speed} km/h")
        else:
            print("No puede acelerar estando estacionado. Tiene que avanzar")
    def speed_down(self):
        if self.status == "Avanzando...":
            if self.speed > 0:
                self.speed -= 10
            else:
                print("Su velocidad es de 0. se ha detenido")
                self.status = "Detenido"
        else:
            print("El auto esta estacionado. Para bajar la velocidad tiene que avanzar")

ferrari = Car()

print(f'Nuevo modelo de: {ferrari.brand} ')
print(f'Es un {ferrari.model}, color {ferrari.color}')
up_to_car = input("Quieres conducir? (S/N)").upper()
if up_to_car == "S":
    while True:
        print("Seleccione cada una de las opciones para usar el auto")
        print("avanzar: [1], detenerse: [2], girar a la izquierda: [3]")
        print("girar a la derecha: [4], acelerar: [5], frenar: [6], estacionar: [7]")
        options = int(input())
        print("===============================================================================\n")
        if (options < 7 and options > 0):  
            match options:
                case 1:
                    ferrari.advance()
                    print(ferrari.status)
                case 2:
                    ferrari.stop()
                    print(ferrari.status)
                case 3:
                    ferrari.turn_to_the_left()
                case 4:
                    ferrari.turn_to_the_rigth()
                case 5:
                    ferrari.speed_up()
                case 6:
                    ferrari.speed_down()
                case 6:
                    ferrari.status = "Estacionado"
                    print(ferrari.status)
        else:
            print("Opcion no valida")
        if ferrari.status == "Estacionado":
            print(f"Gracias por probar el nuevo {ferrari.brand} {ferrari.model}")
            break
else:
    print("Que lastima :(")

    