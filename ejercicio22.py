import numpy as np

# Matriz original 3x4
A = np.array([[1, 2, 3, 4],
              [5, 6, 7, 8],
              [9, 10, 11, 12]])

print("Matriz original (3x4):")
print(A)

# ===============================
# 🔹 Método 1: reshape
# ===============================

B = A.reshape(2, 6)
C = A.reshape(1, 12)

print("\nMatriz 2x6 (reshape):")
print(B)

print("\nMatriz 1x12 (reshape):")
print(C)

# ===============================
# 🔹 Método 2: manual con for
# ===============================

# Guardar elementos en lista
elementos = []

for i in range(A.shape[0]):
    for j in range(A.shape[1]):
        elementos.append(A[i, j])

# Crear matriz 2x6 manual
B_manual = np.zeros((2, 6), dtype=int)

contador = 0
for i in range(2):
    for j in range(6):
        B_manual[i, j] = elementos[contador]
        contador += 1

# Crear matriz 1x12 manual
C_manual = np.zeros((1, 12), dtype=int)

contador = 0
for i in range(1):
    for j in range(12):
        C_manual[i, j] = elementos[contador]
        contador += 1

print("\nMatriz 2x6 (manual):")
print(B_manual)

print("\nMatriz 1x12 (manual):")
print(C_manual)

# ===============================
# ⭐ EXTRA (nivel 7)
# ===============================

# Verificar cantidad de elementos
print("\nCantidad de elementos original:", A.size)
print("Cantidad en 2x6:", B.size)
print("Cantidad en 1x12:", C.size)

# Verificar que los métodos coinciden
print("\n¿B reshape == B manual?")
print(np.array_equal(B, B_manual))

print("\n¿C reshape == C manual?")
print(np.array_equal(C, C_manual))

# Error numérico (nivel pro)
error_B = np.linalg.norm(B - B_manual)
error_C = np.linalg.norm(C - C_manual)

print("\nError entre B y B_manual:", error_B)
print("Error entre C y C_manual:", error_C)