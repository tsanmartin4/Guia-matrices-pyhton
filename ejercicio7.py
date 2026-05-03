import numpy as np

# Crear matriz cuadrada aleatoria (por ejemplo 4x4)
A = np.random.randint(0, 10, (4,4))

print("Matriz A:")
print(A)

# Convertir a vector columna
vector_columna = A.reshape(-1, 1)

print("\nVector columna:")
print(vector_columna)

