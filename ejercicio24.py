import numpy as np

# Crear matriz de ejemplo
A = np.random.randint(0, 10, (3, 4))

print("Matriz A:")
print(A)

# ===============================
# 🔹 Contar filas
# ===============================
filas = 0

for _ in A:
    filas += 1

# ===============================
# 🔹 Contar columnas
# ===============================
columnas = 0

for _ in A[0]:
    columnas += 1

print("\nDimensiones (usando for):")
print(f"Filas: {filas}, Columnas: {columnas}")

# ===============================
# ⭐ EXTRA (nivel 7)
# ===============================

# Comparar con método real
print("\nDimensiones usando shape:")
print(A.shape)

# Verificar si coinciden
if (filas, columnas) == A.shape:
    print("\nLas dimensiones coinciden correctamente")
else:
    print("\nError en el cálculo")

# Extra PRO: contar todos los elementos
total = 0

for i in range(filas):
    for j in range(columnas):
        total += 1

print("\nCantidad total de elementos:", total)
print("Verificación con size:", A.size)