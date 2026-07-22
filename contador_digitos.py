num=int(input("Ingrese un número entero: "))
if num == 0:
    print("El número es cero.")
    digitos=1
else:
    digitos=0
    if num < 0:
        num = abs(num)
    while num != 0:
        num //= 10
        digitos += 1
print("Cantidad de dígitos:", digitos)