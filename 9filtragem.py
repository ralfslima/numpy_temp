import numpy as np

idades = np.array([15, 18, 22, 30, 16, 40, 25])

# Selecionando pessoas maiores de idade
maiores = idades[idades >= 18]

print("Todas as idades:", idades)
print("Maiores de idade:", maiores)

# Selecionando pessoas com idade acima de 20
acima_20 = idades[idades > 20]

print("Acima de 20 anos:", acima_20)

# Selecionando idades menores que 18
menores = idades[idades < 18]

print("Menores de idade:", menores)