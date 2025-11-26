cantidad = int(input("Ingrese cuántos productos va a registrar: "))

productosv = []
total = 0

for i in range(cantidad):
    print(f"Producto {i + 1}:")
    nombre = input("Ingrese el nombre del producto: ")

    while True:
        try:
            precio = int(input("Digite el valor del producto: "))
            break
        except ValueError:
            print("Digite un valor numérico. Lo que ingresaste no lo fue.")

    vencido = input("¿El producto está vencido? (s/n): ").lower()

    # Solo agregamos si el producto está vencido (s)
    if vencido == "n":
        productosv.append({"nombre": nombre, "precio": precio})
        total = total + precio

print("\n--- Productos no vencidos ---")
for producto in productosv:
    print(f"{producto['nombre']}: {producto['precio']}")

print(f"\nCosto total: {total}")