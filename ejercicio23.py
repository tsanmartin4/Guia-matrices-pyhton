import numpy as np

# Definir dimensiones
filas = 3
columnas = 4

# Crear matriz vacía
A = np.zeros((filas, columnas), dtype=int)

# Llenar la matriz elemento por elemento
for i in range(filas):
    for j in range(columnas):
        A[i, j] = np.random.randint(0, 10)

print("Matriz A:")
print(A)

# Crear matriz transpuesta vacía
A_transpuesta = np.zeros((columnas, filas), dtype=int)

# Calcular transpuesta elemento por elemento
for i in range(filas):
    for j in range(columnas):
        A_transpuesta[j, i] = A[i, j]

print("\nMatriz transpuesta calculada con for:")
print(A_transpuesta)

# Extra: comparar con la transpuesta de NumPy
print("\nTranspuesta usando A.T:")
print(A.T)

print("\n¿Son iguales?")
print(np.array_equal(A_transpuesta, A.T))