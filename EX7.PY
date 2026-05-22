numeros = []
pares   = []

for i in range(1, 101):
    numeros.append(i)

for n in numeros:
    if n % 2 == 0:
        pares.append(n)

print("Pares de 1 a 100:", pares)