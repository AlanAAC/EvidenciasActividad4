while True:
    print("1. Suma 2. Resta 3. Multiplicación 4. División 5. Salir")
    op=int(input("Ingrese una opción: "))
    if op==5:
        break
    a=float(input("Ingrese primer número: "))
    b=float(input("Ingrese segundo número: "))
    match op:
        case 1: print("Resultado:", a+b)
        case 2: print("Resultado:", a-b)
        case 3: print("Resultado:", a*b)
        case 4:
            if b!=0:
                print("Resultado:", a/b)
            else:
                print("Error: División por cero.")

    respuesta=input("¿Desea realizar otra operación? (s/n): ").lower()
    if respuesta == "n":
        break