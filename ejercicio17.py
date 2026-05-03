import numpy as np

# Crear matriz aleatoria (puede ser rectangular o cuadrada)
A = np.random.randn(4, 3)

print("Matriz A:")
print(A)

# Descomposición SVD
U, S, Vt = np.linalg.svd(A)

print("\nMatriz U:")
print(U)

print("\nValores singulares S:")
print(S)

print("\nMatriz V^T:")
print(Vt)




#Extra
# Reconstrucción de la matriz
Sigma = np.zeros((A.shape[0], A.shape[1]))
np.fill_diagonal(Sigma, S)

A_reconstruida = U @ Sigma @ Vt

print("\nMatriz reconstruida:")
print(A_reconstruida)

print("\n¿Son iguales?")
print(np.allclose(A, A_reconstruida))