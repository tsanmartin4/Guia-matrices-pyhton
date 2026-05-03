import numpy as np

# Matriz aleatoria
A = np.random.randint(0, 10, (4,4))

print("Matriz original:")
print(A)

# Crear matriz diagonal
A_diag = np.diag(np.diag(A))

print("\nMatriz con solo la diagonal:")
print(A_diag)

# ===============================
# ⭐ EXTRA: verificar que es diagonal
# ===============================

es_diagonal = True

for i in range(A_diag.shape[0]):
    for j in range(A_diag.shape[1]):
        if i != j and A_diag[i, j] != 0:
            es_diagonal = False

print("\n¿Es matriz diagonal?")
print(es_diagonal)