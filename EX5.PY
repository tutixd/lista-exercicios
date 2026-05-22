palavras = []
palavras.append("banana")
palavras.append("uva")
palavras.append("melancia")
palavras.append("kiwi")
palavras.append("abacaxi")

mais_longa = max(palavras, key=len)
mais_curta = min(palavras, key=len)

print("Mais longa:", mais_longa)
print("Mais curta:", mais_curta)