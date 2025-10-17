#Pide al usuario que ingrese dos números y ,
# determina cuál es el mayor o si son iguales.

print("Ingrese el primer número:")
num1 = float(input())
print("Ingrese el segundo número:")
num2 = float(input())
if num1 > num2:
    print("El número mayor es:", num1)
elif num2 > num1:
    print("El número mayor es:", num2)
else:
    print("Los números son iguales.")
    