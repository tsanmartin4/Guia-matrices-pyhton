import numpy as np;

k = 4    #escalar

A = np.random.randint(0, 10, (3,3))

print("El escalar es: ", k)
print("La matriz es: ", A)

B = k * A
print("La matriz multiplicada por el escalar es: ", B)

