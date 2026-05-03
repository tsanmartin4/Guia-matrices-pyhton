import numpy as np
import math

tolerancia = 1e-12
suma = 0
n = 0

while True:
    n += 1
    
    termino = 1 / (((2*n - 1)**2) * ((2*n + 1)**2))
    suma += termino
    
    pi_aprox = math.sqrt(16*suma + 8)
    diferencia = abs(math.pi - pi_aprox)
    
    if diferencia <= tolerancia:
        break

print("Cantidad de términos necesarios:", n)
print("Valor aproximado de pi:", f"{pi_aprox:.15f}")
print("Valor real de pi:", f"{math.pi:.15f}")
print("Diferencia:", f"{diferencia:.15e}")