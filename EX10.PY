tabuleiro = [" ", " ", " ",
             " ", " ", " ",
             " ", " ", " "]

jogador = "X"

while True:

    print(tabuleiro[0], "|", tabuleiro[1], "|", tabuleiro[2])
    print(tabuleiro[3], "|", tabuleiro[4], "|", tabuleiro[5])
    print(tabuleiro[6], "|", tabuleiro[7], "|", tabuleiro[8])

    posicao = int(input("Escolha uma posição de 0 até 8: "))

    if tabuleiro[posicao] == " ":
        tabuleiro[posicao] = jogador
    else:
        print("Posição ocupada!")
        continue

    if tabuleiro[0] == tabuleiro[1] == tabuleiro[2] != " ":
        print("Jogador", jogador, "venceu!")
        break

    elif tabuleiro[3] == tabuleiro[4] == tabuleiro[5] != " ":
        print("Jogador", jogador, "venceu!")
        break

    elif tabuleiro[6] == tabuleiro[7] == tabuleiro[8] != " ":
        print("Jogador", jogador, "venceu!")
        break

    if jogador == "X":
        jogador = "O"
    else:
        jogador = "X"