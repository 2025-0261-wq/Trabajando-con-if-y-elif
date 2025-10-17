# Pide al usuario tres números y muestra el mayor de ellos.

print("Ingrese el primer número:")
num1 = float(input())
print("Ingrese el segundo número:")
num2 = float(input())
print("Ingrese el tercer número:")
num3 = float(input())   
if num1 >= num2 and num1 >= num3:
    print("El número mayor es:", num1)
elif num2 >= num1 and num2 >= num3:
    print("El número mayor es:", num2)
else:
    print("El número mayor es:", num3)
    
