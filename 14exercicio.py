# Importar numpy
import numpy as np

# Notas dos alunos
notas = np.array([7.5, 8.0, 5.0, 9.5, 6.0, 4.5, 10.0, 8.5])

# 1. Exibir todas as notas contidas no array
print(f"NOTAS DA TURMA {notas}")

# 2. Exiba a média da turma
print(f"MÉDIA DA TURMA {np.mean(notas)}")

# 3. Exiba a manor e a menor nota
print("Maior nota:", np.max(notas))
print("Menor nota:", np.min(notas))

# 4. Exiba a quantidade de notas
print("Quantidade de notas:", notas.size)

# 5. Exibir todas as notas 7 ou superior
aprovados = notas[notas >= 7]
print("\nAlunos aprovados:")
print(aprovados)

# 6. Exibir todas as notas inferiores a 7
reprovados = notas[notas < 7]

print("\nAlunos reprovados:")
print(reprovados)

# 7. Quantidade de notas maiores ou iguals a 7
print("\nQuantidade de aprovados:", aprovados.size)

# 8. Quantidade de notas inferiores a 7
print("Quantidade de reprovados:", reprovados.size)

# 9. Percentual de notas 7 ou superior
# Dica: (qtdNotas7OuSuperior / qtdNotas) * 100
percentual = (aprovados.size / notas.size) * 100
print("Percentual de aprovação:", percentual, "%")