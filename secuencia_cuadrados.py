N=int(input("Número positivo: "))
i=1
while True:
    print(i**2, end=" ")
    i += 1
    if i > N:
        break
print("\nFin. Cantidad de números cuadrados desde 1 hasta", N)