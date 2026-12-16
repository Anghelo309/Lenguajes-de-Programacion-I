import tkinter as tk
from tkinter import messagebox


def leer_datos(entrada):
    texto = entrada.get().replace(",", " ").split()
    return [int(x) for x in texto]


def mostrar_arreglo(numeros):
    return "[" + ", ".join(str(n) for n in numeros) + "]"


def ordenar_burbuja(numeros, salida):
    n = len(numeros)

    for i in range(n - 1):
        salida.insert(tk.END, f"\nPasada {i + 1}: (i={i}) j varia de 0 a {n - 2 - i}\n")

        for j in range(n - 1 - i):
            salida.insert(tk.END, f"\tj={j}: {numeros[j]} > {numeros[j + 1]}?  ")

            if numeros[j] > numeros[j + 1]:
                aux = numeros[j]
                numeros[j] = numeros[j + 1]
                numeros[j + 1] = aux

                salida.insert(tk.END, f"Si, intercambio  {mostrar_arreglo(numeros)}\n")
            else:
                salida.insert(tk.END, f"No  {mostrar_arreglo(numeros)}\n")

        salida.insert(tk.END, f"\tResultado: {mostrar_arreglo(numeros)}\n")


def ejecutar(entrada, salida):
    salida.delete("1.0", tk.END)

    try:
        numeros = leer_datos(entrada)
    except ValueError:
        messagebox.showerror("Error", "Ingrese solo numeros enteros separados por espacios")
        return

    if len(numeros) < 2:
        messagebox.showwarning("Aviso", "Ingrese al menos 2 numeros")
        return

    salida.insert(tk.END, f"Numero = {mostrar_arreglo(numeros)}\n")
    salida.insert(tk.END, "Prueba de escritorio:\n")

    ordenar_burbuja(numeros, salida)

    salida.insert(tk.END, f"\nResultado final: {mostrar_arreglo(numeros)}\n")


def limpiar(entrada, salida):
    entrada.delete(0, tk.END)
    salida.delete("1.0", tk.END)
    entrada.insert(0, "64 25 12 22 11")


def main():
    ventana = tk.Tk()
    ventana.title("Ordenacion Burbuja")
    ventana.geometry("640x520")

    marco = tk.Frame(ventana)
    marco.pack(pady=10)

    tk.Label(marco, text="Numeros:").grid(row=0, column=0, padx=5)

    entrada = tk.Entry(marco, width=30)
    entrada.grid(row=0, column=1, padx=5)
    entrada.insert(0, "64 25 12 22 11")

    salida = tk.Text(ventana, width=75, height=24, font=("Consolas", 10))

    tk.Button(marco, text="Ordenar", command=lambda: ejecutar(entrada, salida)).grid(row=0, column=2, padx=5)
    tk.Button(marco, text="Limpiar", command=lambda: limpiar(entrada, salida)).grid(row=0, column=3, padx=5)

    salida.pack(padx=10, pady=10)

    ventana.mainloop()


main()