def unidades(n):
    if n == 0: return ""
    if n == 1: return "uno"
    if n == 2: return "dos"
    if n == 3: return "tres"
    if n == 4: return "cuatro"
    if n == 5: return "cinco"
    if n == 6: return "seis"
    if n == 7: return "siete"
    if n == 8: return "ocho"
    if n == 9: return "nueve"

def decenas(n):
    if n == 10: return "diez"
    if n == 11: return "once"
    if n == 12: return "doce"
    if n == 13: return "trece"
    if n == 14: return "catorce"
    if n == 15: return "quince"
    if n == 20: return "veinte"
    if n == 30: return "treinta"
    if n == 40: return "cuarenta"
    if n == 50: return "cincuenta"
    if n == 60: return "sesenta"
    if n == 70: return "setenta"
    if n == 80: return "ochenta"
    if n == 90: return "noventa"

num = int(input("Ingresa un número del 0 al 99: "))

if num < 0 or num > 99:
    print("Número fuera de rango")

elif num < 10:
    print("cero" if num == 0 else unidades(num))

elif num < 16 or num % 10 == 0:
    print(decenas(num))

elif num < 20:
    print("dieci" + unidades(num % 10))

elif num < 30:
    print("veinti" + unidades(num % 10))

else:
    print(decenas(num // 10 * 10) + " y " + unidades(num % 10))
