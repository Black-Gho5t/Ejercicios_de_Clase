# Crear una clase llamada alumno con los atributos: nombre, año de nacimiento, carrera
# a partir de la clase llamada alumno, crea un objeto llamado estudiante
# asignar los valores de los atributos de un estudiante (por ejemplo tus datos)
# mostrar en pantalla los valores de los atributos, pero además de mostrar el año de nacimiento,
# también mostrar la edad (aproximada)
from datetime import date

class Alumno():
    def __init__(self):
        self.name = ''
        self.birth_year = 0
        self.carrera = ''

    # getters
    def get_name(self):
        return self.name
    
    def get_birth_year(self):
        return self.birth_year
    
    def get_carrera(self):
        return self.carrera

    # setters
    def set_name(self, name):
        self.name = name
    
    def set_birth_year(self, birth_year):
        self.birth_year = birth_year
    
    def set_carrera(self, carrera):
        self.carrera = carrera

estudiante = Alumno()



estudiante.set_name('yader')
estudiante.set_carrera('Ing. Software')
estudiante.set_birth_year(2007)

edad = date.today().year - estudiante.get_birth_year()

print(f"Nombre del estudiante: {estudiante.get_name()}")
print(f"Carrera que estudia: {estudiante.get_carrera()}")
print(f"Año de nacimiento: {estudiante.get_birth_year()}")
print(f"Edad aproximada: {edad}")