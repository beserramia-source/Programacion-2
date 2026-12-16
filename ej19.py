# Los argumentos que tienen el igual son opcionales y pueden ir en cualquier orden.
# Los que no los tienen son obligatorios.
# Clase: Tipo de variable definida por una biblioteca

import tkinter as tk
import random

secreto = random.randint(1, 20)

app = tk.Tk()
resultado = tk.StringVar(app)
entrada = tk.StringVar(app)
vidas = 6
vidasSV = tk.StringVar(app)

vidasSV.set("Vidas: " + str(vidas))

# Colores azul marino
FONDO = "#0B1D3A"
AZUL_MARINO = "#142B4F"
AZUL_MEDIO = "#1E3A5F"
AZUL_CLARO = "#A9C7E8"
CELESTE = "#5B8DB8"
BLANCO = "#F0F4FA"


def intentar():
    global vidas

    if vidas <= 0:
        resultado.set("Perdiste... TT ¡Intentalo de nuevo! :D")
        return

    vidas = vidas - 1
    vidasSV.set("Vidas: " + str(vidas))

    numero = int(entrada.get())

    if numero < secreto:
        resultado.set("Ingresa un número más grande :b")

    if numero > secreto:
        resultado.set("Ingresa un número más pequeño :b")

    if numero == secreto:
        resultado.set("¡Ganaste! Felicitaciones :D")


app.geometry("500x500")
app.configure(background=FONDO)

tk.Wm.wm_title(app, "¡Adivina el número!")

tk.Label(
    app,
    text="¡Adivina el número entre el 1 y 20!",
    font=("Century Gothic", 20),
    bg=AZUL_MEDIO,
    fg=BLANCO,
    justify="center"
).pack(fill=tk.BOTH)

tk.Label(
    app,
    textvariable=vidasSV,
    font=("Trebuchet MS", 20),
    bg=AZUL_MARINO,
    fg=AZUL_CLARO,
    justify="center"
).pack(fill=tk.BOTH, expand=False)

tk.Entry(
    app,
    fg=BLANCO,
    bg=AZUL_MEDIO,
    insertbackground=BLANCO,
    justify="center",
    textvariable=entrada,
    font=("Arial", 20),
    width=10
).pack(pady=10)

tk.Button(
    app,
    text="¡Intenta!",
    bg=CELESTE,
    fg="white",
    activebackground=AZUL_CLARO,
    activeforeground=FONDO,
    font=("Arial", 16),
    command=intentar
).pack(fill=tk.BOTH)

tk.Label(
    app,
    textvariable=resultado,
    font=("Trebuchet MS", 20),
    bg=AZUL_MARINO,
    fg=BLANCO,
    justify="center"
).pack(fill=tk.BOTH, expand=True)

app.mainloop()

# app.mainloop() refresca continuamente lo que está en la pantalla.
# pady sirve para el espacio vertical.
# width sirve para indicar el ancho del Entry.