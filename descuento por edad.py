#Un cine ofrece un descuento del 50% a personas mayores de 60 años.
#  Solicita la edad del usuario y determina si aplica para el descuento.

print("Ingrese su edad:")
edad = int(input())
if edad <= 0 or edad > 100:
    print("Edad no válida")
elif edad >= 60:
    print("Aplica para el descuento del 50%")
else:
    print("No aplica para el descuento")
    