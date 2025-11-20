import numpy as np
import matplotlib.pyplot as plt

# Crear arreglo x con 300 puntos entre -4π y 4π
x = np.linspace(-4 * np.pi, 4 * np.pi, 300)

# Calcular funciones
sin_x = np.sin(x)
cos_x = np.cos(x)
tan_x = np.tan(x)

# Limitar tan(x) entre -3 y 3
tan_x_clipped = np.clip(tan_x, -3, 3)

# Crear figura con 2 filas y 2 columnas
fig, axs = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle("Funciones Trigonométricas", fontsize=16)

# Subplot 1: sin(x)
axs[0, 0].plot(x, sin_x, color='blue', linestyle='-', marker='o', markersize=4)
axs[0, 0].set_title("Seno (sin(x))")
axs[0, 0].set_xlabel("x")
axs[0, 0].set_ylabel("sin(x)")

# Subplot 2: cos(x)
axs[0, 1].plot(x, cos_x, color='green', linestyle='--', marker='s', markersize=4)
axs[0, 1].set_title("Coseno (cos(x))")
axs[0, 1].set_xlabel("x")
axs[0, 1].set_ylabel("cos(x)")

# Subplot 3: tan(x) limitada
axs[1, 0].plot(x, tan_x_clipped, color='red', linestyle=':', marker='^', markersize=4)
axs[1, 0].set_title("Tangente (tan(x) limitada)")
axs[1, 0].set_xlabel("x")
axs[1, 0].set_ylabel("tan(x)")

# Subplot 4: sin(x) y cos(x) juntas
axs[1, 1].plot(x, sin_x, color='purple', linestyle='-', label='sin(x)')
axs[1, 1].plot(x, cos_x, color='orange', linestyle='--', label='cos(x)')
axs[1, 1].set_title("Seno y Coseno juntos")
axs[1, 1].set_xlabel("x")
axs[1, 1].set_ylabel("Valor")
axs[1, 1].legend()

# Ajustar diseño
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()