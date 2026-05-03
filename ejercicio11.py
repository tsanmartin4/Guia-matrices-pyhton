import numpy as np
import time
import matplotlib.pyplot as plt

# Tamaños de matrices (al menos 10 puntos)
tamaños = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

tiempos = []

for n in tamaños:
    A = np.random.rand(n, n)

    inicio = time.time()  # equivalente a tic
    
    try:
        np.linalg.inv(A)  # invertir matriz
    except:
        pass  # por si no es invertible

    fin = time.time()  # equivalente a toc
    
    tiempos.append(fin - inicio)

# Graficar
plt.figure()
plt.plot(tamaños, tiempos, marker='o')
plt.xlabel("Dimensión de la matriz (n x n)")
plt.ylabel("Tiempo (segundos)")
plt.title("Tiempo de inversión vs tamaño de matriz")
plt.grid()

plt.show()