import numpy as np

a = np.array([10, 20, 30])
b = np.array([40, 50, 60])

# Concatenando
resultado = np.concatenate((a, b))

print("Resultado:", resultado)

# Empilhando verticalmente
print("Vertical:")
print(np.vstack((a, b)))

# Empilhando horizontalmente
print("Horizontal:")
print(np.hstack((a, b)))