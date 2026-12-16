import tkinter as tk
from tkinter import messagebox

def generar_tabla():
    try:
        n = int(entrada.get())
    except ValueError:
        messagebox.showerror("Error", "Ingrese un número entero válido")
        return

    resultado.delete(1.0, tk.END)
    resultado.insert(tk.END, f"Tabla de multiplicar del {n}\n")
    resultado.insert(tk.END, "-" * 25 + "\n")

    for i in range(1, 13):
        resultado.insert(tk.END, f"{n} x {i} = {n * i}\n")

ventana = tk.Tk()
ventana.title("Tabla de multiplicar")
ventana.geometry("320x420")

tk.Label(ventana, text="Ingrese el número:").pack(pady=5)

entrada = tk.Entry(ventana, justify="center")
entrada.pack(pady=5)

tk.Button(ventana, text="Generar tabla", command=generar_tabla).pack(pady=5)

resultado = tk.Text(ventana, width=30, height=15)
resultado.pack(pady=10)

ventana.mainloop()