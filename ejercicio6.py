import numpy as np

# Matriz base (puedes usar la del ejercicio 5)
A = np.random.randint(0, 10, (4,4))

print("Matriz original A:")
print(A)

# Columnas impares (1,3,...)
columnas_impares = A[:, ::2]

print("\nColumnas impares:")
print(columnas_impares)

# Filas pares (2,4,...)
filas_pares = A[1::2, :]

print("\nFilas pares:")
print(filas_pares)


