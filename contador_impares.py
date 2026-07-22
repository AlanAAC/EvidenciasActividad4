N=int(input("Número positivo: "))
i=1
while True:
    if i % 2 == 1:
        print(i, end=" ")
    i += 1
    if i > N:
        break
print("\nFin. Cantidad de números impares desde 1 hasta", N)