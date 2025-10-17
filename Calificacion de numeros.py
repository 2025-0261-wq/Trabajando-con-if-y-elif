#Pide al usuario tres números y determina si son todos positivos,
#  todos negativos, mixtos o si hay ceros.

print ("Ingrese el primer numero:")
num = float(input())
print ("Ingrese el segundo numero:")
num2 = float(input())
print ("Ingrese el tercer numero:")
num3 = float(input())
if num > 0 and num2 > 0 and num3 > 0:
    print("Los tres numeros son positivos.")
elif num < 0 and num2 < 0 and num3 < 0:
    print("Los tres numeros son negativos.")
elif num == 0 or num2 == 0 or num3 == 0:
    print("Hay al menos un cero entre los numeros.")
else:
    print("Los numeros son mixtos.") 
    



