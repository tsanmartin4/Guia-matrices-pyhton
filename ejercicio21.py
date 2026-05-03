import numpy as np;


n = int(input("Ingresar el numero de filas y columnas de la matriz: "))

matriz = []


for i in range(n):                       #Me pide que ingrese los elementos de cada fila de la matriz separadas por espacios
    fila = list(map(float, input(f"ingrese los elementos de la fila {i+1} separados por espacios: ").split()))
    matriz.append(fila)
    



A = np.array(matriz)                      #Muestra la matriz ingresada por la persona
print("La matriz ingresada es: ")
print(A)


if A.shape[0] == A.shape[1]:     #Verifica si la matriz es ortogonal, primero si es cuadrada, luego si el producto de la matriz por su transpuesta es igual a la matriz identidad
    I =np.eye(A.shape[0])
    
    if np.allclose(A@A.T, I):
        print("La matriz es ortogonal")
    else:
        print("La matriz no es ortogonal")
else:
    print("La matriz no es cuadrada, por lo tanto no es ortogonal")
    
    
    
det = np.linalg.det(A)
print("El determinante de la matriz es:", round(det, 4))

