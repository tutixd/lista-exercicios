pares   = []
impares = []

for i in range(1, 11):
    if i % 2 == 0:
        pares.append(i)
    else:
        impares.append(i)

juntos = []
juntos.extend(pares)
juntos.extend(impares)

print("Pares:",   pares)
print("Ímpares:", impares)
print("Juntos:",  juntos)