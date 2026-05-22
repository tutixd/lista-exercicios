frase = input("Digite uma frase: ")

palavras_temp = frase.split()

palavras = []
for p in palavras_temp:
    palavras.append(p)

print("Lista de palavras:", palavras)