# Solicita tres números que representan longitudes y determina si pueden formar un
# triángulo (la suma de dos lados debe ser mayor que el tercero).

print("Ingrese la primera longitud:")
lado1 = float(input())
print("Ingrese la segunda longitud:")
lado2 = float(input())
print("Ingrese la tercera longitud:")
lado3 = float(input())
if (lado1 + lado2 > lado3) and (lado1 + lado3 > lado2) and (lado2 + lado3 > lado1):
    print("Las longitudes pueden formar un triángulo.")
else:
    print("Las longitudes no pueden formar un triángulo.")
    

