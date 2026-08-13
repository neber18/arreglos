import tkinter as tk
from tkinter import messagebox

# 1. Declaración e inicialización de las listas
# Lista unidimensional de tamaño 5 

lista_1d = ["manzana", "banana", "pera", "uva", "naranja"]

# Lista bidimensional de tamaño 3x3
lista_2d = [
    ["rojo", "azul", "verde"],
    ["amarillo", "negro", "blanco"],
    ["gris", "rosado", "morado"]
]

# Funciones para cada botón


def mostrar_listas():
    texto = "Lista 1D: " + str(lista_1d) + "\n\n"
    texto += "Lista 2D:\n"
    for fila in lista_2d:
        texto += str(fila) + "\n"
    resultado.config(text=texto)


def acceder_1d():
    elemento = lista_1d[1]  # el segundo elemento
    resultado.config(text="El segundo elemento de la lista 1D es: " + elemento)


def acceder_2d():
    elemento = lista_2d[1][1]  # fila 2, columna 2
    resultado.config(text="El elemento en la fila 2, columna 2 es: " + elemento)


def insertar_1d():
    lista_1d.insert(2, "Estructura de datos")  # posición 3 = índice 2
    resultado.config(text='Se insertó "Estructura de datos" en la posición 3.\n' + str(lista_1d))


def eliminar_2d():
    eliminado = lista_2d[2][2]  # fila 3, columna 3
    del lista_2d[2][2]
    resultado.config(text="Se eliminó el elemento: " + eliminado + "\n" + str(lista_2d))


def buscar_1d():
    if "Estructura de datos" in lista_1d:
        indice = lista_1d.index("Estructura de datos")
        resultado.config(text='"Estructura de datos" se encontró en el índice: ' + str(indice))
    else:
        resultado.config(text='"Estructura de datos" no está en la lista. Primero usa el botón de insertar.')


def buscar_2d():
    valor = entrada_buscar.get()
    fila2 = lista_2d[1]  # segunda fila
    if valor in fila2:
        indice = fila2.index(valor)
        resultado.config(text='"' + valor + '" se encontró en la fila 2, en el índice: ' + str(indice))
    else:
        resultado.config(text='"' + valor + '" no está en la fila 2.\nFila 2 es: ' + str(fila2))


# Ventana principal


ventana = tk.Tk()
ventana.title("Taller de Listas")
ventana.geometry("500x600")

titulo = tk.Label(ventana, text="TALLER DE LISTAS", font=("Arial", 16, "bold"))
titulo.pack(pady=10)

# Punto 1
tk.Label(ventana, text="1. Declaración e inicialización", font=("Arial", 11, "bold")).pack(pady=(10, 0))
tk.Button(ventana, text="Mostrar listas", command=mostrar_listas).pack(pady=5)

# Punto 2
tk.Label(ventana, text="2. Acceso a elementos", font=("Arial", 11, "bold")).pack(pady=(10, 0))
tk.Button(ventana, text="Acceder 2do elemento (1D)", command=acceder_1d).pack(pady=5)
tk.Button(ventana, text="Acceder fila2-columna2 (2D)", command=acceder_2d).pack(pady=5)

# Punto 3
tk.Label(ventana, text="3. Inserción y eliminación", font=("Arial", 11, "bold")).pack(pady=(10, 0))
tk.Button(ventana, text="Insertar en posición 3 (1D)", command=insertar_1d).pack(pady=5)
tk.Button(ventana, text="Eliminar fila3-columna3 (2D)", command=eliminar_2d).pack(pady=5)

# Punto 4
tk.Label(ventana, text="4. Búsqueda de elementos", font=("Arial", 11, "bold")).pack(pady=(10, 0))
tk.Button(ventana, text="Buscar 'Estructura de datos' (1D)", command=buscar_1d).pack(pady=5)

tk.Label(ventana, text="Buscar un color en la fila 2:").pack(pady=(10, 0))
entrada_buscar = tk.Entry(ventana)
entrada_buscar.pack(pady=5)
tk.Button(ventana, text="Buscar en fila 2 (2D)", command=buscar_2d).pack(pady=5)

# Resultado
resultado = tk.Label(ventana, text="Aquí aparecerán los resultados", wraplength=450, justify="left", bg="lightyellow")
resultado.pack(pady=20, fill="x", padx=10)

ventana.mainloop()