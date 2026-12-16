import tkinter as tk
from tkinter import messagebox

MAX_DATOS = 50


def buscar():
    texto = entry_datos.get().strip()
    if texto == "":
        messagebox.showwarning("Aviso", "Ingrese los datos separados por comas")
        return

    try:
        A = [int(x.strip()) for x in texto.split(",") if x.strip() != ""]
    except ValueError:
        messagebox.showerror("Error", "Todos los datos deben ser numeros enteros separados por comas")
        return

    if len(A) == 0 or len(A) > MAX_DATOS:
        messagebox.showerror("Error", "Ingrese entre 1 y " + str(MAX_DATOS) + " datos")
        return

    try:
        dato = int(entry_buscar.get())
    except ValueError:
        messagebox.showerror("Error", "El dato a buscar debe ser un entero")
        return

    lbl_datos.config(text="Los datos ingresados son: " + " ".join(map(str, A)))

    encontrado = False
    resultado = ""
    for i in range(len(A)):
        if dato == A[i]:
            resultado += "Dato encontrado\nIndice: " + str(i) + "\nIteracion: " + str(i + 1) + "\n\n"
            encontrado = True

    if not encontrado:
        resultado = "Dato no encontrado"

    lbl_resultado.config(text=resultado)


ventana = tk.Tk()
ventana.title("Busqueda Lineal")

tk.Label(ventana, text="Datos (separados por comas):").grid(row=0, column=0, padx=5, pady=5)
entry_datos = tk.Entry(ventana, width=40)
entry_datos.grid(row=0, column=1, padx=5, pady=5)

tk.Label(ventana, text="Dato que desea buscar:").grid(row=1, column=0, padx=5, pady=5)
entry_buscar = tk.Entry(ventana, width=10)
entry_buscar.grid(row=1, column=1, padx=5, pady=5, sticky="w")

tk.Button(ventana, text="Buscar", command=buscar).grid(row=2, column=0, columnspan=2, pady=5)

lbl_datos = tk.Label(ventana, text="", wraplength=450, justify="left")
lbl_datos.grid(row=3, column=0, columnspan=2, padx=5)

lbl_resultado = tk.Label(ventana, text="", justify="left")
lbl_resultado.grid(row=4, column=0, columnspan=2, padx=5, pady=5)

ventana.mainloop()