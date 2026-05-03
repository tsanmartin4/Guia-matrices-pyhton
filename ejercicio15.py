import numpy as np;

A = np.array([
    [1, 2, 3],                 #Matriz inicial
    [4, 5, 6],
    [7, 8, 0]
])

B = np.array ([1, 1, 1])                          #Valores del vector resultado

solucion = np.linalg.solve(A,B)


print("La solucion del sitema de ecuaciones es: ")
print(f"x = {solucion[0]:.4f}")
print(f"y = {solucion[1]:.4f}")
print(f"z = {solucion[2]:.4f}")


#Otra forma de resolverlo las matrices ya estan definidas arriba


det = np.linalg.det(A)              #ocupamos el determinante para verificar si tiene solucion unica, si el determinante es cero no tendra solucion

if det !=0:
    solucion = np.linalg.solve(A, B)
    print("Ocupando el determinante, la solucion del sistema de ecuaciones es: ")
    print(f"x = {solucion[0]:.4f}")
    print(f"y = {solucion[1]:.4f}")
    print(f"z = {solucion[2]:.4f}")
else:
    print("El sistema no tiene solucion unica, el determinante es cero.")
    
    
det = np.linalg.det(A)
print("El determinante de la matriz es: ", det)

rango = np.linalg.matrix_rank(A)
print("El rango de la matriz es: ", rango)

