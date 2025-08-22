# Nombre de la empresa
empresa = "Mascarillas Seguras"

# Precio por mascarilla
precio_mascarilla = 500

# Listado de precios por artículo
print("Listado de precios por artículo:")
print(f"Mascarilla lavable: ${precio_mascarilla}")

# Cantidad de mascarillas
X = int(input("Ingrese la cantidad de mascarillas que desea comprar: "))

# Tipo de envío
print("Tipo de envío:")
print("1 - Misma comuna ($1000)")
print("2 - Comuna aledaña ($2000)")
print("3 - Otra comuna ($3000)")
envio_tipo = int(input("Seleccione el tipo de envío (1/2/3): "))

# Calcular subtotal
subtotal = X * precio_mascarilla

# Calcular envío
if subtotal > 15000:
    envio = 0
elif envio_tipo == 1:
    envio = 1000
elif envio_tipo == 2:
    envio = 2000
else:
    envio = 3000

# Calcular IVA (19%)
iva = 0.19 * subtotal

# Total a pagar
total = subtotal + envio + iva

# Mostrar resultado
print("\n----- Resumen de compra -----")
print(f"Subtotal: ${subtotal}")
print(f"Envío: ${envio}")
print(f"IVA (19%): ${iva:.2f}")
print(f"Total a pagar: ${total:.2f}")
