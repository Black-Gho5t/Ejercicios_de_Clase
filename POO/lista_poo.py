import color

class DatosPersona:
    # poner metodo constructor
    def __init__(self):
        self.personas = [] # crea una lista vacia para guardar los datos
        # self  para acceder a los atributos

    # este metodo agrega a la lista los datos de la persona que estan en una sublista
    def agregar_persona(self,nombre,edad):
            datos  =[nombre, edad] # se crea la sublista con los 2 datos
        # se agrega a la lista de personas , la sublista de datos
            self.personas.append(datos)
            print(f" la persona {nombre} con edad {edad} se ha agregado a la lista")

            # metodo para listar a las personas que se encuentran en la lista
    def listar_personas(self):
        if len(self.personas) == 0: # validar si hay personas en la lista
            print(" No hay personas en la lista")
        else:
            print("\n===== Lista de persona =====")
            for dato in self.personas:
                print("Nombre :",dato[0], "\tEdad:", dato[1])

    # metodo para buscar una persona reccoreinedo la lista
    def buscar_persona(self,nombre):
        print(f"\nbuscando al la persona {nombre}")
        # recorrer la lista para buscar el "nombre"
        for dato in self.personas:
            if dato[0] == nombre:
                print(color.verde(),"persona encontrada")
                print("Nombre :",dato[0])
                print("edad :",dato[1],color.reset())
                return # este return termina el ciclo y sale del metodo sin devolver nada
        print(color.rojo() , "persona no encontrada"+ color.reset() ) # si se termino el ciclo y no se encontro  

# crear el objeto 
estudiante = DatosPersona()

# agergar estudiante a la lista
estudiante.agregar_persona("jose",18)
estudiante.agregar_persona("emiliano",19)
estudiante.agregar_persona("Liz",20)

# listar a los estudiantes que se encunetran en la lista
estudiante.listar_personas()

#buscar a un estudiante
estudiante.buscar_persona("yader")
estudiante.buscar_persona("emiliano")