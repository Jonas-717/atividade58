# Leia uma frase e mostre:
# A palavra mais longa e a mais curta.
# A quantidade total de palavras digitadas.
# Dica: use split().

frase = input("Digite uma frase : ").split()

print("")
print(f"Foram {len(frase)} palavras")
print(f"A maior palavra é : {min(frase)}")
print(f"A menor palavra é : {max(frase)}")