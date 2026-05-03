import numpy as np

# Crear matriz cuadrada aleatoria
A = np.random.randint(1, 10, (3,3))  # evitamos ceros para mayor estabilidad

print("Matriz A:")
print(A)

# Calcular número condicionante
cond = np.linalg.cond(A)

print("\nNúmero condicionante de A:")
print(cond)



#Mide que tan sensible es la solución de un sistema de ecuaciones lineales a cambios en los datos. Un número condicionante alto indica que pequeñas perturbaciones en los datos pueden causar grandes cambios en la solución, lo que sugiere que el sistema es mal condicionado. Por otro lado, un número condicionante bajo indica que el sistema es bien condicionado y las soluciones son estables frente a perturbaciones.