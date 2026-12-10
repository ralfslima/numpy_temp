import numpy as np

notas = np.array([5, 7, 8, 4, 10, 6, 9])

# Notas maiores ou iguais a 7
aprovados = notas[notas >= 7]

# Notas menores que 7
reprovados = notas[notas < 7]

print("Aprovados:", aprovados)
print("Reprovados:", reprovados)

# Notas entre 6 e 9
intermediarias = notas[(notas >= 6) & (notas <= 9)]

print("Notas entre 6 e 9:", intermediarias)