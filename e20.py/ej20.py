
import tkinter as tk
from tkinter import messagebox

# Funcion para cifrar y descifrar
def cifrar_cesar(mensaje, desplazamiento):

    resultado = ""

    for letra in mensaje:

        if letra.isalpha():

            if letra.isupper():
                inicio = ord('A')
            else:
                inicio = ord('a')

            nueva_letra = chr(
                (ord(letra) - inicio + desplazamiento) % 26 + inicio
            )

            resultado += nueva_letra

        else:
            resultado += letra

    return resultado


# Funcion para cifrar
def cifrar():

    mensaje = entrada_mensaje.get("1.0", tk.END).strip()

    try:
        desplazamiento = int(entrada_desplazamiento.get())

        resultado = cifrar_cesar(mensaje, desplazamiento)

        salida.delete("1.0", tk.END)
        salida.insert(tk.END, resultado)

    except ValueError:
        messagebox.showerror("Error", "Ingresá un desplazamiento válido")


# Funcion para descifrar
def descifrar():

    mensaje = entrada_mensaje.get("1.0", tk.END).strip()

    try:
        desplazamiento = int(entrada_desplazamiento.get())

        resultado = cifrar_cesar(mensaje, -desplazamiento)

        salida.delete("1.0", tk.END)
        salida.insert(tk.END, resultado)

    except ValueError:
        messagebox.showerror("Error", "Ingresá un desplazamiento válido")


# Funcion para limpiar
def limpiar():

    entrada_mensaje.delete("1.0", tk.END)
    entrada_desplazamiento.delete(0, tk.END)
    salida.delete("1.0", tk.END)


# Crear ventana
ventana = tk.Tk()
ventana.title("Cifrado César")
ventana.geometry("500x500")
ventana.config(bg="#0B1B3A")

# Titulo
titulo = tk.Label(
    ventana,
    text="CIFRADO CÉSAR",
    font=("Arial", 22, "bold"),
    bg="#0B1B3A",
    fg="white"
)
titulo.pack(pady=20)

# Mensaje
tk.Label(
    ventana,
    text="Ingresá tu mensaje:",
    bg="#0B1B3A",
    fg="white",
    font=("Arial", 12)
).pack()

entrada_mensaje = tk.Text(
    ventana,
    height=4,
    width=45,
    font=("Arial", 11)
)
entrada_mensaje.pack(pady=10)

# Desplazamiento
tk.Label(
    ventana,
    text="Desplazamiento:",
    bg="#0B1B3A",
    fg="white",
    font=("Arial", 12)
).pack()

entrada_desplazamiento = tk.Entry(
    ventana,
    font=("Arial", 12),
    justify="center"
)
entrada_desplazamiento.pack(pady=10)

# Botones
botones = tk.Frame(ventana, bg="#0B1B3A")
botones.pack(pady=15)

tk.Button(
    botones,
    text="CIFRAR",
    command=cifrar,
    bg="#1E90FF",
    fg="white",
    font=("Arial", 11, "bold"),
    width=12
).grid(row=0, column=0, padx=8)

tk.Button(
    botones,
    text="DESCIFRAR",
    command=descifrar,
    bg="#4169E1",
    fg="white",
    font=("Arial", 11, "bold"),
    width=12
).grid(row=0, column=1, padx=8)

# Resultado
tk.Label(
    ventana,
    text="Resultado:",
    bg="#0B1B3A",
    fg="white",
    font=("Arial", 12)
).pack()

salida = tk.Text(
    ventana,
    height=4,
    width=45,
    font=("Arial", 11)
)
salida.pack(pady=10)

# Boton limpiar
tk.Button(
    ventana,
    text="LIMPIAR",
    command=limpiar,
    bg="#708090",
    fg="white",
    font=("Arial", 11, "bold"),
    width=15
).pack(pady=10)

# Ejecutar ventana
ventana.mainloop()
