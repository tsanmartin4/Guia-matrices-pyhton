import numpy as np

# Definir matriz
A = np.array([[4, 2],
              [1, 3]])

print("Matriz A:")
print(A)

# Calcular autovalores y autovectores
valores, vectores = np.linalg.eig(A)

print("\nAutovalores:")
print(valores)

print("\nAutovectores:")
print(vectores)