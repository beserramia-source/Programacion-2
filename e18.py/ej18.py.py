from PIL import Image, ImageFilter
import matplotlib.pyplot as plt
import numpy as np

imagen = Image.open("kenma.webp")

matriz = np.array(imagen)

imagen_filtrada = imagen.filter(ImageFilter.GaussianBlur(radius=2))

matriz_filtrada = np.array(imagen_filtrada)

plt.subplot(1, 2, 1)
plt.imshow(matriz)
plt.title("Imagen original")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(matriz_filtrada)
plt.title("Imagen con desenfoque Gaussiano")
plt.axis("off")

plt.show()
