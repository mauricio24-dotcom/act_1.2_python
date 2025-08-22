numero = int(input("Ingrese un número positivo: "))

if numero > 0:
    print(f"\nTabla de multiplicar del {numero}:")
    
    
    for i in range(1, 11):
        resultado = numero * i
        print(f"{numero} x {i} = {resultado}")
else:
    print("Error: el número ingresado no es positivo.")
