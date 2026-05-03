import numpy as np

# Definimos dos matrices compatibles
A = np.array([[1, 2, 3],
              [4, 5, 6]])

B = np.array([[7, 8],
              [9, 10],
              [11, 12]])

print("Matriz A:")
print(A)

print("\nMatriz B:")
print(B)

# Calculamos (AB)'
lado_izquierdo = (A @ B).T

# Calculamos B'A'
lado_derecho = B.T @ A.T

print("\n(AB)' =")
print(lado_izquierdo)

print("\nB'A' =")
print(lado_derecho)

# Verificamos si son iguales
print("\n¿Son iguales?")
print(np.array_equal(lado_izquierdo, lado_derecho))