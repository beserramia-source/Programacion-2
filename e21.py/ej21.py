
import tkinter as tk
from tkinter import ttk, messagebox

# Conversiones disponibles
conversiones = {

    "Longitud": {
        "Metros a Kilómetros": lambda x: x / 1000,
        "Metros a Millas": lambda x: x / 1609.344,
        "Centímetros a Pulgadas": lambda x: x / 2.54,
        "Metros a Pies": lambda x: x * 3.28084
    },

    "Temperatura": {
        "Celsius a Fahrenheit": lambda x: (x * 9/5) + 32,
        "Celsius a Kelvin": lambda x: x + 273.15,
        "Fahrenheit a Kelvin": lambda x: (x - 32) * 5/9 + 273.15
    },

    "Masa": {
        "Kilogramos a Libras": lambda x: x * 2.20462,
        "Gramos a Onzas": lambda x: x / 28.3495,
        "Toneladas a Kilogramos": lambda x: x * 1000
    },

    "Velocidad": {
        "Km/h a M/s": lambda x: x / 3.6,
        "Km/h a Mph": lambda x: x / 1.60934,
        "Km/h a Nudos": lambda x: x / 1.852
    },

    "Volumen": {
        "Litros a Galones": lambda x: x / 3.78541,
        "Litros a Pies Cubicos": lambda x: x / 28.3168
    },

    "Monedas": {
        "Pesos a Dolares": lambda x: x / 1000,
        "Pesos a Reales": lambda x: x / 200,
        "Pesos a Euros": lambda x: x / 1100
    }
}


# Actualizar las conversiones
def cambiar_categoria(*args):

    categoria = categoria_var.get()

    opciones = list(conversiones[categoria].keys())

    combo_conversion["values"] = opciones
    combo_conversion.current(0)


# Realizar conversion
def convertir():

    try:
        valor = float(entrada.get().replace(",", "."))

        categoria = categoria_var.get()
        conversion = combo_conversion.get()

        funcion = conversiones[categoria][conversion]

        resultado = funcion(valor)

        etiqueta_resultado.config(
            text=f"Resultado: {resultado:.4f}"
        )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Ingresá un número válido"
        )

    except KeyError:
        messagebox.showerror(
            "Error",
            "Seleccioná una conversión"
        )


# Crear ventana
ventana = tk.Tk()
ventana.title("Conversor de unidades")
ventana.geometry("500x450")
ventana.config(bg="#0B1B3A")
ventana.resizable(False, False)


# Titulo
titulo = tk.Label(
    ventana,
    text="CONVERSOR DE UNIDADES",
    font=("Arial", 20, "bold"),
    bg="#0B1B3A",
    fg="white"
)
titulo.pack(pady=20)


# Categoria
tk.Label(
    ventana,
    text="Elegí una categoría:",
    font=("Arial", 12),
    bg="#0B1B3A",
    fg="white"
).pack(pady=5)

categoria_var = tk.StringVar()
categoria_var.set("Longitud")

menu_categoria = tk.OptionMenu(
    ventana,
    categoria_var,
    *conversiones.keys(),
    command=cambiar_categoria
)

menu_categoria.config(
    width=25,
    bg="#4169E1",
    fg="white",
    font=("Arial", 11)
)

menu_categoria.pack(pady=8)


# Conversion
tk.Label(
    ventana,
    text="Elegí la conversión:",
    font=("Arial", 12),
    bg="#0B1B3A",
    fg="white"
).pack(pady=5)

combo_conversion = ttk.Combobox(
    ventana,
    state="readonly",
    width=30
)

combo_conversion.pack(pady=8)
combo_conversion["values"] = list(
    conversiones["Longitud"].keys()
)
combo_conversion.current(0)


# Entrada de valor
tk.Label(
    ventana,
    text="Ingresá el valor:",
    font=("Arial", 12),
    bg="#0B1B3A",
    fg="white"
).pack(pady=5)

entrada = tk.Entry(
    ventana,
    font=("Arial", 12),
    justify="center",
    width=25
)

entrada.pack(pady=10)


# Boton convertir
boton = tk.Button(
    ventana,
    text="CONVERTIR",
    command=convertir,
    bg="#4169E1",
    fg="white",
    font=("Arial", 12, "bold"),
    width=20
)

boton.pack(pady=15)


# Resultado
etiqueta_resultado = tk.Label(
    ventana,
    text="Resultado:",
    font=("Arial", 14, "bold"),
    bg="#0B1B3A",
    fg="white"
)

etiqueta_resultado.pack(pady=15)


# Ejecutar programa
ventana.mainloop()
