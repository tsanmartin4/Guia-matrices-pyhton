import numpy as np;


constante = 2
print("La constante es: ", constante)



A = np.random.randint(0, 5, (3,3))
print("La matriz A es: ", A)


#Suma de constante con matriz

B = A + constante
print("La suma de la constante con la matriz A es: ", B)

C = np.random.randint(0, 5, (3,3))
print("La matriz C es: ", C)

#Suma de matrices

D = A + C
print("La suma de las matrices A y C es: ", D)


