import numpy as np;


n = int(input("Ingrese el tamaño de la matriz: "))

A = np.random.randint(0, 10, (n, n))

print("Matriz A: ")
print(A)


det = np.linalg.det(A)
print(f"El determinante de A es: {det: .4f}")




if not np.isclose(det, 0):
    A_inv = np.linalg.inv(A)
    print("La matriz inversa de A es: ")
    print(A_inv)
else:
    print("La matriz A no es invertible, ya que su determinante es cero.")



producto = A @ A_inv
print("El producto de A por su inversa es: ")
print(producto)




trans = A @ A.T
print("El producto de A por su transpuesta es: ")
print(trans)




