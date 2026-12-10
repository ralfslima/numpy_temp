import numpy as np

numeros = np.arange(1, 10)

print("Array original:")
print(numeros)

# Transformando em uma matriz 3x3
matriz = numeros.reshape(3, 3)

print("Matriz:")
print(matriz)

# Transpondo a matriz
print("Matriz transposta:")
print(matriz.T)

# Transformando a matriz em um array unidimensional
print("Array novamente:")
print(matriz.flatten())