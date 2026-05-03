import numpy as np
import time

N = 100000# ajustable

# ===============================
# 🔹 Método 1: usando for
# ===============================

inicio = time.perf_counter()

suma_for = 0

for n in range(1, N+1):
    suma_for += (n**2 + 1) * (np.exp(n) - 4)

fin = time.perf_counter()

tiempo_for = fin - inicio

print("Resultado con for:", suma_for)
print("Tiempo con for:", tiempo_for)

# ===============================
# 🔹 Método 2: vectorizado
# ===============================

inicio = time.perf_counter()

n = np.arange(1, N+1)

suma_vec = np.sum((n**2 + 1) * (np.exp(n) - 4))

fin = time.perf_counter()

tiempo_vec = fin - inicio

print("\nResultado vectorizado:", suma_vec)
print("Tiempo vectorizado:", tiempo_vec)

# ===============================
# ⭐ Comparación
# ===============================

print("\n¿Resultados similares?")
print(np.isclose(suma_for, suma_vec))

print("\nDiferencia de tiempo:")
print("for:", tiempo_for)
print("vectorizado:", tiempo_vec)




##Lo que aparece al principio es normal ya que es un numero extremadamente grande