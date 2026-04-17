lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

operador = input("Ingrese su nombre: ")
while not operador.isalpha():
    print("Solo se aceptan letras.")
    operador = input("Ingrese su nombre: ")

opcion = 0

while opcion != 5:
    print("\n1) Reservar 2) Cancelar 3) Ver agenda 4) Resumen 5) Salir")
    opcion = input("Opcion: ")

    if not opcion.isdigit():
        print("Ingrese solo numeros.")
        continue

    opcion = int(opcion)

    if opcion < 1 or opcion > 5:
        print("Fuera de las opciones.")
        continue

    if opcion == 1:
        dia = input("Dia (1 = Lunes, 2 = Martes): ")
        while not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error!")
            dia = input("Dia (1 = Lunes, 2 = Martes): ")

        dia = int(dia)

        nombre = input("Nombre del paciente: ")
        while not nombre.isalpha():
            print("Solo letras")
            nombre = input("Nombre del paciente: ")

        if dia == 1:
            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Ya existe ese paciente")
            elif lunes1 == "":
                lunes1 = nombre
                print("Turno reservado.")
            elif lunes2 == "":
                lunes2 = nombre
                print("Turno reservado.")
            elif lunes3 == "":
                lunes3 = nombre
                print("Turno reservado.")
            elif lunes4 == "":
                lunes4 = nombre
                print("Turno reservado.")
            else:
                print("No hay turnos libres")
        else:
            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Ya existe ese paciente")
            elif martes1 == "":
                martes1 = nombre
                print("Turno reservado.")
            elif martes2 == "":
                martes2 = nombre
                print("Turno reservado.")
            elif martes3 == "":
                martes3 = nombre
                print("Turno reservado.")
            else:
                print("No hay turnos libres")

    elif opcion == 2:
        dia = input("Dia (1 = Lunes, 2 = Martes): ")
        while not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error")
            dia = input("Dia (1 = Lunes, 2 = Martes): ")

        dia = int(dia)

        nombre = input("Nombre a cancelar: ")
        while not nombre.isalpha():
            print("Solo letras")
            nombre = input("Nombre: ")

        if dia == 1:
            if lunes1 == nombre:
                lunes1 = ""
                print("Turno cancelado.")
            elif lunes2 == nombre:
                lunes2 = ""
                print("Turno cancelado.")
            elif lunes3 == nombre:
                lunes3 = ""
                print("Turno cancelado.")
            elif lunes4 == nombre:
                lunes4 = ""
                print("Turno cancelado.")
            else:
                print("No encontrado")
        else:
            if martes1 == nombre:
                martes1 = ""
                print("Turno cancelado.")
            elif martes2 == nombre:
                martes2 = ""
                print("Turno cancelado.")
            elif martes3 == nombre:
                martes3 = ""
                print("Turno cancelado.")
            else:
                print("No encontrado")

    elif opcion == 3:
        dia = input("Dia (1 = Lunes, 2 = Martes): ")
        while not dia.isdigit() or int(dia) not in [1, 2]:
            print("Error")
            dia = input("Dia (1 = Lunes, 2 = Martes): ")

        dia = int(dia)

        if dia == 1:
            if lunes1 != "":
                print("Turno 1:", lunes1)
            else:
                print("Turno 1: (Libre)")

            if lunes2 != "":
                print("Turno 2:", lunes2)
            else:
                print("Turno 2: (Libre)")

            if lunes3 != "":
                print("Turno 3:", lunes3)
            else:
                print("Turno 3: (Libre)")

            if lunes4 != "":
                print("Turno 4:", lunes4)
            else:
                print("Turno 4: (Libre)")
        else:
            if martes1 != "":
                print("Turno 1:", martes1)
            else:
                print("Turno 1: (Libre)")

            if martes2 != "":
                print("Turno 2:", martes2)
            else:
                print("Turno 2: (Libre)")

            if martes3 != "":
                print("Turno 3:", martes3)
            else:
                print("Turno 3: (Libre)")

    elif opcion == 4:
        ocupados_lunes = 0
        if lunes1 != "":
            ocupados_lunes += 1
        if lunes2 != "":
            ocupados_lunes += 1
        if lunes3 != "":
            ocupados_lunes += 1
        if lunes4 != "":
            ocupados_lunes += 1

        ocupados_martes = 0
        if martes1 != "":
            ocupados_martes += 1
        if martes2 != "":
            ocupados_martes += 1
        if martes3 != "":
            ocupados_martes += 1

        print("Lunes:", ocupados_lunes, "ocupados,", 4 - ocupados_lunes, "libres")
        print("Martes:", ocupados_martes, "ocupados,", 3 - ocupados_martes, "libres")

        if ocupados_lunes > ocupados_martes:
            print("Mas cargado: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Mas cargado: Martes")
        else:
            print("Empate")

    elif opcion == 5:
        print("Saliendo...")
