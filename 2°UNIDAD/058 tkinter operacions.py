import tkinter as tk
from tkinter import messagebox

def seleccionar(entry):
    global campo_activo
    campo_activo = entry
    entrada1.config(bg="white")
    entrada2.config(bg="white")
    entry.config(bg="#d9ecff")

def presionar(valor):
    campo_activo.insert(tk.END, valor)

def borrar():
    campo_activo.delete(0, tk.END)

def limpiar_todo():
    entrada1.delete(0, tk.END)
    entrada2.delete(0, tk.END)
    resultado.config(text="")
    seleccionar(entrada1)

def calcular():
    try:
        a = float(entrada1.get())
        b = float(entrada2.get())
    except ValueError:
        messagebox.showerror("Error", "Ingrese dos números válidos")
        return

    suma = a + b
    resta = a - b
    multiplicacion = a * b

    if b == 0:
        division = "No se puede dividir entre 0"
    else:
        division = a / b

    resultado.config(
        text=f"Suma: {suma}\n"
             f"Resta: {resta}\n"
             f"Multiplicación: {multiplicacion}\n"
             f"División: {division}"
    )

ventana = tk.Tk()
ventana.title("Operaciones básicas")
ventana.resizable(False, False)

campo_activo = None

tk.Label(ventana, text="Número 1:").grid(row=0, column=0, padx=5, pady=5)
entrada1 = tk.Entry(ventana, justify="right", font=("Arial", 14), width=15)
entrada1.grid(row=0, column=1, columnspan=2, padx=5, pady=5)

tk.Label(ventana, text="Número 2:").grid(row=1, column=0, padx=5, pady=5)
entrada2 = tk.Entry(ventana, justify="right", font=("Arial", 14), width=15)
entrada2.grid(row=1, column=1, columnspan=2, padx=5, pady=5)

entrada1.bind("<FocusIn>", lambda e: seleccionar(entrada1))
entrada2.bind("<FocusIn>", lambda e: seleccionar(entrada2))

botones = [
    ("7", 2, 0), ("8", 2, 1), ("9", 2, 2),
    ("4", 3, 0), ("5", 3, 1), ("6", 3, 2),
    ("1", 4, 0), ("2", 4, 1), ("3", 4, 2),
    ("0", 5, 0), (".", 5, 1), ("-", 5, 2)
]

for texto, fila, columna in botones:
    tk.Button(
        ventana, text=texto, width=5, height=2,
        font=("Arial", 12),
        command=lambda t=texto: presionar(t)
    ).grid(row=fila, column=columna, padx=3, pady=3)

tk.Button(ventana, text="Borrar", width=5, height=2,
          command=borrar).grid(row=6, column=0, padx=3, pady=3)

tk.Button(ventana, text="Limpiar", width=5, height=2,
          command=limpiar_todo).grid(row=6, column=1, padx=3, pady=3)

tk.Button(ventana, text="Calcular", width=5, height=2, bg="#4caf50", fg="white",
          command=calcular).grid(row=6, column=2, padx=3, pady=3)

resultado = tk.Label(ventana, text="", justify="left", font=("Arial", 11))
resultado.grid(row=7, column=0, columnspan=3, padx=10, pady=10)

seleccionar(entrada1)

ventana.mainloop()