import numpy as np
import math

tolerancia = 1e-12
suma = 0
n = 0

# Serie de Leibniz
while True:
    termino = ((-1)**n) / (2*n + 1)
    suma += termino

    pi_aprox = 4 * suma
    diferencia = abs(math.pi - pi_aprox)

    if diferencia < tolerancia:
        break

    n += 1

    # Límite de seguridad para no dejar pegado el computador
    if n > 10**6:
        print("Se alcanzó el límite de 1.000.000 términos sin llegar a la tolerancia.")
        break

print("Cantidad de términos usados:", n)
print("Valor aproximado de pi:", f"{pi_aprox:.15f}")
print("Valor real de pi:", f"{math.pi:.15f}")
print("Diferencia:", f"{diferencia:.15e}")

# Comparación con los primeros 100 términos
suma_100 = 0

for i in range(100):
    suma_100 += ((-1)**i) / (2*i + 1)

pi_100 = 4 * suma_100
diferencia_100 = abs(math.pi - pi_100)

print("\nComparación con 100 términos:")
print("Pi con 100 términos:", f"{pi_100:.15f}")
print("Valor real de pi:", f"{math.pi:.15f}")
print("Diferencia con 100 términos:", f"{diferencia_100:.15e}")
