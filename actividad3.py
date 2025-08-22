# Paso 1: Pedir al usuario un número
numero = int(input("Ingrese un número positivo: "))

# Paso 2: Verificar si es positivo
if numero > 0:
    print(f"\nTabla de multiplicar del {numero}:")
    
    # Paso 3: Recorrer del 1 al 10 con un ciclo for
    for i in range(1, 11):
        resultado = numero * i
        print(f"{numero} x {i} = {resultado}")
else:
    print("Error: el número ingresado no es positivo.")
