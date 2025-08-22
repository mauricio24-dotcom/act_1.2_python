# Nombre de la empresa
print("===================================")
print("      SÁNDWICHES EL GRUPO4")
print("===================================")
print("Menú:")
print("1) Churrasco     $1.500")
print("2) Completo      $1.000")
print("3) Vegetariano   $2.000")
print("4) Barros Luco   $3.000")
print("===================================\n")

# Precios
precio_churrasco = 1500
precio_completo = 1000
precio_vegetariano = 2000
precio_barros_luco = 3000

# Pedir cantidades al cliente
churrascos = int(input("¿Cuántos churrascos desea? "))
completos = int(input("¿Cuántos completos desea? "))
vegetarianos = int(input("¿Cuántos vegetarianos desea? "))
barros_luco = int(input("¿Cuántos Barros Luco desea? "))

# Calcular subtotal
subtotal = (churrascos * precio_churrasco +
            completos * precio_completo +
            vegetarianos * precio_vegetariano +
            barros_luco * precio_barros_luco)

# Preguntar si tiene código de descuento
descuento_aplicado = input("¿Tiene código de descuento? (s/n): ").lower()
descuento = 0

if descuento_aplicado == "s":
    descuento = subtotal * 0.10   # 10% de descuento
    subtotal -= descuento  # aplicar descuento

# Calcular IVA (19%)
iva = subtotal * 0.19
total = subtotal + iva

# Mostrar boleta
print("\n===================================")
print("          BOLETA EL GRUPO 4")
print("===================================")
if descuento > 0:
    print(f"Subtotal original:     ${round(subtotal + descuento)}")
    print(f"Descuento (10%):       -${round(descuento)}")
    print(f"Subtotal con descuento:${round(subtotal)}")
else:
    print(f"Subtotal:              ${round(subtotal)}")
print(f"IVA (19%):             ${round(iva)}")
print("-----------------------------------")
print(f"TOTAL A PAGAR:         ${round(total)}")
print("===================================")



