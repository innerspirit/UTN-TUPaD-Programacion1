energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
racha_forzar = 0
bloqueo = False

nombre = input("Ingrese su nombre: ")
while not nombre.isalpha():
    print("Solo letras")
    nombre = input("Ingrese su nombre: ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not bloqueo:
    print(f"\nAgente: {nombre}")
    print(f"Energia: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3 | Alarma: {alarma}")

    print("1) Forzar cerradura")
    print("2) Hackear panel")
    print("3) Descansar")

    opcion = input("Opcion: ")
    while not opcion.isdigit() or int(opcion) not in [1, 2, 3]:
        print("Error: opcion invalida")
        opcion = input("Opcion: ")

    opcion = int(opcion)

    if opcion == 1:
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        if racha_forzar == 3:
            print("Forzaste demasiado. Se trabo la cerradura!")
            alarma = True
            racha_forzar = 0
        elif energia < 40:
            print("Riesgo de alarma (1-3)")
            num = input("Elegi numero: ")

            while not num.isdigit() or int(num) not in [1, 2, 3]:
                print("Ingrese un numero valido.")
                num = input("Elegi numero: ")

            if int(num) == 3:
                print("Se activo la alarma")
                alarma = True
            else:
                if alarma == False:
                    cerraduras_abiertas += 1
                    print("Cerradura abierta")
        else:
            if alarma == False:
                cerraduras_abiertas += 1
                print("Cerradura abierta")

    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        for i in range(4):
            print(f"Hackeando... paso {i + 1}")
            codigo_parcial += "A"

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Cerradura abierta por hackeo")
        else:
            print("Hackeo en progreso... todavia no se abrio una cerradura")

    elif opcion == 3:
        energia += 15
        if energia > 100:
            energia = 100

        tiempo -= 1
        racha_forzar = 0

        if alarma:
            energia -= 10
            print("La alarma te drena energia")

    if energia < 0:
        energia = 0

    if tiempo < 0:
        tiempo = 0

    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        bloqueo = True

print("\n--- RESULTADO ---")

if cerraduras_abiertas == 3:
    print("VICTORIA: Abriste la boveda")
elif bloqueo:
    print("DERROTA: Sistema bloqueado por alarma")
else:
    print("DERROTA: Sin energia o sin tiempo")
