#Pide tres longitudes y determina si el triángulo es equilátero, 
# isósceles o escaleno.

print("Ingrese la longitud del primer lado:")
lado1 = float(input())
print("Ingrese la longitud del segundo lado:")
lado2 = float(input())
print("Ingrese la longitud del tercer lado:")
lado3 = float(input())
if lado1 == lado2 == lado3:
    print("El triángulo es equilátero")
elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
    print("El triángulo es isósceles")
else:
    print("El triángulo es escaleno")