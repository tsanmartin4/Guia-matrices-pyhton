import numpy as np

# Matriz cuadrada
A = np.array([[2, 1, 3],
              [1, 0, 2],
              [4, 1, 8]], dtype=float)

print("Matriz A:")
print(A)

# Calcular determinante
det = np.linalg.det(A)

print("\nDeterminante de A:")
print(det)

# Verificar si tiene inversa
if np.isclose(det, 0):
    print("\nLa matriz no tiene inversa porque su determinante es cero.")
else:
    # Calcular matriz de cofactores
    n = A.shape[0]
    cofactores = np.zeros((n, n))

    for i in range(n):
        for j in range(n):
            # Eliminar fila i y columna j
            menor = np.delete(np.delete(A, i, axis=0), j, axis=1)

            # Cofactor
            cofactores[i, j] = ((-1) ** (i + j)) * np.linalg.det(menor)

    print("\nMatriz de cofactores:")
    print(cofactores)

    # Matriz adjunta = transpuesta de cofactores
    adjunta = cofactores.T

    print("\nMatriz adjunta:")
    print(adjunta)

    # Inversa usando la fórmula
    A_inv = (1 / det) * adjunta

    print("\nMatriz inversa calculada manualmente:")
    print(A_inv)

    # Extra: comparar con NumPy
    A_inv_numpy = np.linalg.inv(A)

    print("\nMatriz inversa usando NumPy:")
    print(A_inv_numpy)

    print("\n¿Coinciden ambas inversas?")
    print(np.allclose(A_inv, A_inv_numpy))
    
    