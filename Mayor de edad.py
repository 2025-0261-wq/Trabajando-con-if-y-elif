#Solicita la edad de una persona e imprime si es mayor o menor de edad,
#  (mayor de 18 años).

print("Ingrese su edad:")
edad = int(input())
if edad <= 0 or edad > 100:
    print("Edad no válida")
elif edad >= 65:
    print("Es un adulto mayor")
elif edad >= 18:
    print("Es mayor de edad")
else:
    print("Es menor de edad")

   
