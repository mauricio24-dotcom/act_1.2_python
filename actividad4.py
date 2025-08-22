# ----------------------------
# Empresa MABAVI
# ----------------------------
print("=======================================")
print("         MABAVI - ARTÍCULOS CLÍNICOS")
print("   Ubicados en Duoc Padre Alonso de Ovalle")
print("=======================================\n")

# Precios de los productos
precios = {
    "Mascarillas clínicas": 1000,
    "Guantes clínicos": 1000,
    "Delantal clínico": 2000,
    "Amonio Cuaternario": 3000
}

# Mostrar listado de precios
print("LISTADO DE PRECIOS:")
for articulo, precio in precios.items():
    print(f"- {articulo}: ${precio}")
print("=======================================\n")

# Ingreso de cantidades
cant_mascarillas = int(input("Ingrese cantidad de Mascarillas clínicas: "))
cant_guantes = int(input("Ingrese cantidad de Guantes clínicos: "))
cant_delantal = int(input("Ingrese cantidad de Delantal clínico: "))
cant_amonio = int(input("Ingrese cantidad de Amonio Cuaternario: "))

# Calcular subtotal
subtotal = (cant_mascarillas * precios["Mascarillas clínicas"] +
            cant_guantes * precios["Guantes clínicos"] +
            cant_delantal * precios["Delantal clínico"] +
            cant_amonio * precios["Amonio Cuaternario"])

print(f"\nSubtotal: ${subtotal}")

# Verificar código de descuento
codigo = input("¿Tiene código de descuento? (s/n): ").lower()
if codigo == "s":
    descuento = subtotal * 0.10
else:
    descuento = 0

subtotal_desc = subtotal - descuento
print(f"Descuento aplicado: ${descuento}")
print(f"Subtotal con descuento: ${subtotal_desc}")

# Calcular IVA (19%)
iva = subtotal_desc * 0.19
total = subtotal_desc + iva

print(f"IVA (19%): ${iva}")
print(f"TOTAL A PAGAR: ${total}")
print("=======================================")
print("Gracias por comprar en MABAVI 🙌")
