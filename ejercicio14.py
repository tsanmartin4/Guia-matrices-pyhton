import numpy as np

# Crear vector
x = np.array([5, 2, 8, 1, 3, 7])

print("Vector x:")
print(x)

# 1. Acceder al cuarto elemento
cuarto = x[3]

print("\nCuarto elemento:")
print(cuarto)

# 2. Acceder a elementos menores que 3
menores_3 = x[x < 3]

print("\nElementos menores que 3:")
print(menores_3)
