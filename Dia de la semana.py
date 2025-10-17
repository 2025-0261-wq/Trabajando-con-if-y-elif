#Escribe un programa que solicite un número del 1 al 7,
# y muestre el día de la semana correspondiente,
# (1 es lunes, 7 es domingo).

print("Ingrese un número del 1 al 7:")
num = int(input())
if num < 1 or num > 7:
    print("Número no válido")
elif num == 1:
    print("Lunes")
elif num == 2:
    print("Martes")
elif num == 3:
    print("Miércoles")
elif num == 4:
    print("Jueves")
elif num == 5:
    print("Viernes")    
elif num == 6:
    print("Sábado")
else:
    print("Domingo")  