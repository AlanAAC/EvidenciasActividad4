num=int(input("Número para calcular su factorial: "))
factorial=1
if num < 0:
    print("No se puede calcular el factorial de un número negativo.")
else:
    for i in range(1, num + 1):
        factorial *= i
    print("El factorial de", num, "es:", factorial)