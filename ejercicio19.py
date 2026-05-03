import numpy as np

# Crear matriz cuadrada aleatoria
A = np.random.randint(0, 10, (3,3))

print("Matriz A:")
print(A)

# Calcular la traza
traza = np.trace(A)

print("\nTraza de la matriz:")
print(traza)


#Relacion con autovalores, deberian ser muy parecidos o cercana a la traza
valores, _ = np.linalg.eig(A)

print("\nSuma de autovalores:")
print(np.sum(valores))

print("\nTraza:")
print(traza)