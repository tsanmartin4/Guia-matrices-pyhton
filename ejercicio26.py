import numpy as np
import time
import matplotlib.pyplot as plt

# Lista para guardar los tiempos
tiempos = []

# Repetir 30 veces
for i in range(30):
    A = np.random.rand(300, 300)

    inicio = time.perf_counter()
    A_inv = np.linalg.inv(A)
    fin = time.perf_counter()

    tiempo = fin - inicio
    tiempos.append(tiempo)

    print(f"Repetición {i+1}: {tiempo:.6f} segundos")

# Crear boxplot
plt.figure(figsize=(6, 5))
plt.boxplot(tiempos)
plt.ylabel("Tiempo (segundos)")
plt.title("Tiempo de inversión de matrices 300x300")
plt.grid(True)

plt.show()






# Estadísticas extra
print("\nResumen de tiempos:")
print("Tiempo mínimo:", min(tiempos))
print("Tiempo máximo:", max(tiempos))
print("Tiempo promedio:", np.mean(tiempos))
print("Desviación estándar:", np.std(tiempos))