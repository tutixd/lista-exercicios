import random

alfabeto = list("abcdefghijklmnopqrstuvwxyz")

for i in range(len(alfabeto)):
    troca = random.randint(0, 25)

    letra = alfabeto[i]
    alfabeto[i] = alfabeto[troca]
    alfabeto[troca] = letra

print(alfabeto)

letraUsuario = input("Digite uma letra: ")
posicao = int(input("Digite a posição da letra: "))

if alfabeto[posicao] == letraUsuario:
    print("Acertou!")
else:
    print("Errou!")
    print("A posição correta era:", alfabeto.index(letraUsuario))