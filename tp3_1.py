nombre_cliente = input("Ingrese su nombre: ")
while not nombre_cliente.isalpha():
    print("Ingrese un nombre solo de letras.")
    nombre_cliente = input("Ingrese un nombre valido: ")

print("Nombre valido:", nombre_cliente)

cantidad_productos = input("Cantidad de productos a comprar: ")
while not cantidad_productos.isdigit() or int(cantidad_productos) == 0:
    print("Ingrese una cantidad valida mayor a 0.")
    cantidad_productos = input("Ingrese una cantidad valida: ")

cantidad_productos = int(cantidad_productos)

total_sin_descuento = 0
total_con_descuento = 0

for i in range(1, cantidad_productos + 1):
    precio = input(f"Producto {i} - Precio: ")
    while not precio.isdigit() or int(precio) == 0:
        print("Precio invalido. Ingrese un numero mayor a 0.")
        precio = input(f"Producto {i} - Precio: ")
    precio = int(precio)

    descuento = input("El producto tiene descuento? (S/N): ").lower()
    while descuento not in ("s", "n"):
        print("Ingrese S o N.")
        descuento = input("El producto tiene descuento? (S/N): ").lower()

    total_sin_descuento += precio

    if descuento == "s":
        total_con_descuento += precio * 0.9
    else:
        total_con_descuento += precio

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad_productos

print(f"Cliente: {nombre_cliente}.")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")
