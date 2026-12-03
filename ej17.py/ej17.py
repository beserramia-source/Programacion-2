from PIL import Image
import matplotlib.pyplot as plt
import numpy as np

imagen = Image.open("kenmaa.webp")

matriz = np.array(imagen)

# Función para rotar la imagen
def rotar(matriz, opcion):

    if opcion == 1:
        rotada = np.rot90(matriz, 1)

    elif opcion == 2:
        rotada = np.rot90(matriz, -1)

    elif opcion == 3:
        rotada = np.rot90(matriz, 2)

    else:
        print("Opción incorrecta")
        return None

    return rotada

# Le preguntar al usuario hacia donde desea rotar la imagen
print("1. Rotar 90 grados hacia la izquierda")
print("2. Rotar 90 grados hacia la derecha")
print("3. Rotar 180 grados")

opcion = int(input("Elegí una opción: "))

imagen_rotada = rotar(matriz, opcion)

if imagen_rotada is not None:

    plt.subplot(1, 2, 1)
    plt.imshow(matriz)
    plt.title("Imagen original")
    plt.axis("off")

    plt.subplot(1, 2, 2)
    plt.imshow(imagen_rotada)
    plt.title("Imagen rotada")
    plt.axis("off")

    plt.show()