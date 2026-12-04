import matplotlib.pyplot as plt
import numpy as np

tamanos = ["1 MB", "10 MB", "100 MB"]
aes_cif = [2762, 2852, 2892]
aes_des = [2800, 2782, 2754]
fernet = [177, 198, 186]
sha256 = [2196, 2311, 2220]

x = np.arange(len(tamanos))
ancho = 0.18

fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(x - 1.5 * ancho, aes_cif, ancho, label="AES-GCM cif")
ax.bar(x - 0.5 * ancho, aes_des, ancho, label="AES-GCM des")
ax.bar(x + 0.5 * ancho, fernet, ancho, label="Fernet")
ax.bar(x + 1.5 * ancho, sha256, ancho, label="SHA-256")

ax.set_ylabel("Rendimiento (MB/s)")
ax.set_title("Rendimiento de técnicas de cifrado y hash por tamaño de bloque")
ax.set_xticks(x)
ax.set_xticklabels(tamanos)
ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("grafica_cifrado_mbs.png", dpi=150)
print("Gráfica guardada en grafica_cifrado_mbs.png")
