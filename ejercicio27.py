import numpy as np
import matplotlib.pyplot as plt

# Crear vectores
lat = np.arange(20, 42, 2)
lon = np.arange(10, 32, 2)

print("Vector latitud:")
print(lat)

print("\nVector longitud:")
print(lon)

# Crear grilla
Lon, Lat = np.meshgrid(lon, lat)

print("\nMatriz de longitudes:")
print(Lon)

print("\nMatriz de latitudes:")
print(Lat)

# ===============================
# ⭐ EXTRA: punto específico
# ===============================

i, j = 0, 0  # puedes cambiar este punto

print(f"\nCoordenada en posición [{i},{j}]:")
print("Latitud:", Lat[i, j])
print("Longitud:", Lon[i, j])

# Otro ejemplo de punto
i, j = 3, 4

print(f"\nCoordenada en posición [{i},{j}]:")
print("Latitud:", Lat[i, j])
print("Longitud:", Lon[i, j])

