import numpy as np

numeros = np.array([10, 20, 30, 40, 50, 60])

# Elementos do índice 1 até o 3 (sem incluir o 3)
print(numeros[1:3])

# Do início até o índice 3
print(numeros[:3])

# Do índice 2 até o final
print(numeros[2:])

# Todos os elementos
print(numeros[:])

# Elementos alternados
print(numeros[::2])

# Invertendo o array
print(numeros[::-1])