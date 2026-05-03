import numpy as np;



A =np.random.randint(0, 10, (3,3))

print("Matriz A:", A)

#Calcular el determinante

det_A = np.linalg.det(A)
print("Determinante de A:", det_A)


#Verifica si la matriz es invertible
if not np.isclose(det_A, 0):
    print("\nLa matriz es invertible")
else:
    print("\nLa matriz NO es invertible")