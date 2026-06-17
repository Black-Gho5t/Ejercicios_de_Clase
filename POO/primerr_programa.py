class Persona():
    nombre = ''
    edad = ''
    accion = 'ninguna'

    def status(self):
        print(self.accion)
    # metodo para caminar
    def caminar(self):
        self.accion = 'caminando'
    # metodo para detenerse
    def detener(self):
        self.accion = 'se ha detenido'
    # imprimir todos los datos de la persona
    def datos(self):
        print("Datos")
        print("=================")
        print(self.nombre)
        print(self.edad)
        print(self.accion)

estudiante = Persona()
empleado = Persona()
gerente = Persona()
vigilante = Persona()


# acceder a los atributos
estudiante.nombre = 'Yader Alvarez'
print(estudiante.nombre)

estudiante.status()
print(estudiante.caminar())
estudiante.detener()
estudiante.status()

Persona.caminar()