# Pedir datos por teclado
nombre = input("Ingrese su nombre: ")
edad = int(input("Ingrese su edad: "))
genero = input("Ingrese su género (varón/mujer): ").strip().lower()
celular = input("Ingrese su número de celular: ")

# Mostrar según el género
if genero == "varón" or genero == "hombre":
    print(f"Nombre: {nombre}, Edad: {edad}")
elif genero == "mujer":
    print(f"Nombre: {nombre}, Celular: {celular}")
else:
    print("Género no válido. Debe ingresar 'varón' o 'mujer'.")