import numpy as np

# Definimos dos vectores
A = np.array([1, 2, 3])
B = np.array([4, 5, 6])

print("Vector A:", A)
print("Vector B:", B)

# 1. Producto punto
punto = np.dot(A, B)
print("\nProducto punto:", punto)

# 2. Producto cruz
cruz = np.cross(A, B)
print("Producto cruz:", cruz)

# 3. Producto elemento a elemento
elemento = A * B
print("Producto elemento a elemento:", elemento)