usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False

while intentos < 3 and not acceso:
    print(f"Intento {intentos + 1}/3")

    usuario = input("Ingrese su usuario: ")
    clave = input("Ingrese su clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
        print("Acceso correcto.")
    else:
        print("Las credenciales son invalidas.")
        intentos += 1

if not acceso:
    print("Cuenta bloqueada.")
else:
    opcion = 0

    while opcion != 4:
        print("\n1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
        opcion = input("Opcion: ")

        if not opcion.isdigit():
            print("Ingrese un numero valido.")
            continue

        opcion = int(opcion)

        if opcion < 1 or opcion > 4:
            print("Opcion fuera de rango.")
            continue

        if opcion == 1:
            print("Inscripto.")

        elif opcion == 2:
            nueva = input("Nueva clave: ")

            if len(nueva) < 6:
                print("Debe contener minimo 6 caracteres.")
                continue

            confirmar = input("Confirmar clave: ")

            if nueva == confirmar:
                clave_correcta = nueva
                print("Clave actualizada.")
            else:
                print("Las claves no coinciden.")

        elif opcion == 3:
            print("A darle con todo!")

        elif opcion == 4:
            print("Saliendo del sistema---")
