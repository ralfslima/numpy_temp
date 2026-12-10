import numpy as np

numeros = np.array([50, 10, 40, 20, 30])

# Ordenação crescente
print("Crescente:", np.sort(numeros))

# Ordenação decrescente
print("Decrescente:", np.sort(numeros)[::-1])

# Valores únicos
valores = np.array([10, 20, 10, 30, 20, 40])

print("Valores únicos:", np.unique(valores))