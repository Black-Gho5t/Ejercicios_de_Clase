
s = int(input("Ingrese el día de la semana (1-7): "))

while s < 1 or s > 7:
    print(f"El día {s} no existe")
    s = int(input("Ingrese el día de la semana (1-7): "))



m = int(input("Ingrese el mes del año (1-12): "))

while m < 1 or m > 12:
    print(f"El mes {m} no existe")
    m = int(input("Ingrese el mes del año (1-12): "))



def validar_dia(dia, mes):
    if mes == 2:  # febrero
        return 1 <= dia <= 28
    elif mes == 4 or mes == 6 or mes == 9 or mes == 11:
        return 1 <= dia <= 30
    else:
        return 1 <= dia <= 31



d = int(input("Ingrese el día del mes: "))

while not validar_dia(d, m):
    print(f"El día {d} no es válido para ese mes")
    d = int(input("Ingrese el día del mes: "))



a = int(input("Ingrese el año: "))



def semana(num):
    dias = ["domingo", "lunes", "martes", "miércoles",
            "jueves", "viernes", "sábado"]
    return dias[num - 1]


def mes(num):
    meses = ["enero", "febrero", "marzo", "abril",
             "mayo", "junio", "julio", "agosto",
             "septiembre", "octubre", "noviembre", "diciembre"]
    return meses[num - 1]



fecha = f"{semana(s)} {d} de {mes(m)} de {a}"
print(fecha)
