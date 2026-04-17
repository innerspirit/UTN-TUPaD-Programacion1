print("--- Bienvenido a la arena ---")

# Nombre
nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

# Variables
vida_jugador = 100
vida_enemigo = 100
pociones = 3

danio_pesado = 15
danio_enemigo = 12

print("\n=== INICIO DEL COMBATE ===")

# Combate
while vida_jugador > 0 and vida_enemigo > 0:
    print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
    print("1. Ataque Pesado")
    print("2. Rafaga Veloz")
    print("3. Curar")

    opcion = input("Opcion: ").strip()

    while not opcion.isdigit() or int(opcion) not in [1, 2, 3]:
        print("Error: Ingrese un numero valido.")
        opcion = input("Opcion: ").strip()

    opcion = int(opcion)

    if opcion == 1:
        if vida_enemigo < 20:
            danio = danio_pesado + 7
            print("Golpe critico!")
        else:
            danio = danio_pesado

        vida_enemigo -= danio

        print(f"Atacaste al enemigo por {danio} puntos de dano!")

    elif opcion == 2:
        print(">> Inicias una rafaga de golpes!")
        for i in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de dano")
            if vida_enemigo <= 0:
                break

    elif opcion == 3:
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            print("Te curaste 30 puntos de vida")
        else:
            print("No quedan pociones!")

    if vida_enemigo > 0:
        vida_jugador -= danio_enemigo
        print(f">> El enemigo contraataca por {danio_enemigo} puntos!")

print("\n=== FIN DEL COMBATE ===")

if vida_jugador > 0:
    print(f"VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caido en combate.")
