import tkinter as tk
from tkinter import messagebox

ANCHO = 640
ALTO = 280


def leer_datos(entrada):
    texto = entrada.get().replace(",", " ").split()
    return [int(x) for x in texto]


def mostrar_arreglo(numeros):
    return "[" + ", ".join(str(n) for n in numeros) + "]"


def generar_pasos(numeros):
    pasos = []
    n = len(numeros)

    pasos.append((numeros[:], -1, False, 0, f"Numero = {mostrar_arreglo(numeros)}\nPrueba de escritorio:\n"))

    for i in range(n - 1):
        pasos.append((numeros[:], -1, False, i, f"\nPasada {i + 1}: (i={i}) j varia de 0 a {n - 2 - i}\n"))

        for j in range(n - 1 - i):
            texto = f"\tj={j}: {numeros[j]} > {numeros[j + 1]}?  "
            intercambio = numeros[j] > numeros[j + 1]

            if intercambio:
                aux = numeros[j]
                numeros[j] = numeros[j + 1]
                numeros[j + 1] = aux
                texto += f"Si, intercambio  {mostrar_arreglo(numeros)}\n"
            else:
                texto += f"No  {mostrar_arreglo(numeros)}\n"

            pasos.append((numeros[:], j, intercambio, i, texto))

        pasos.append((numeros[:], -1, False, i + 1, f"\tResultado: {mostrar_arreglo(numeros)}\n"))

    pasos.append((numeros[:], -1, False, n, f"\nResultado final: {mostrar_arreglo(numeros)}\n"))

    return pasos


def dibujar_barras(canvas, numeros, j, intercambio, ordenados):
    canvas.delete("all")

    n = len(numeros)
    maximo = max(max(numeros), 1)
    ancho_barra = ANCHO / n
    alto_util = ALTO - 50

    for k in range(n):
        alto = (numeros[k] / maximo) * alto_util
        x1 = k * ancho_barra + 8
        x2 = (k + 1) * ancho_barra - 8
        y1 = ALTO - 10 - alto
        y2 = ALTO - 10

        if k >= n - ordenados:
            color = "#4caf50"
        elif k == j or k == j + 1:
            color = "#e53935" if intercambio else "#fbc02d"
        else:
            color = "#42a5f5"

        canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="black")
        canvas.create_text((x1 + x2) / 2, y1 - 10, text=str(numeros[k]), font=("Consolas", 11, "bold"))


def animar(indice, pasos, canvas, salida, boton):
    if indice >= len(pasos):
        boton.config(state=tk.NORMAL)
        return

    arreglo, j, intercambio, ordenados, texto = pasos[indice]

    dibujar_barras(canvas, arreglo, j, intercambio, ordenados)
    salida.insert(tk.END, texto)
    salida.see(tk.END)

    canvas.after(700, animar, indice + 1, pasos, canvas, salida, boton)


def ejecutar(entrada, canvas, salida, boton):
    salida.delete("1.0", tk.END)

    try:
        numeros = leer_datos(entrada)
    except ValueError:
        messagebox.showerror("Error", "Ingrese solo numeros enteros separados por espacios")
        return

    if len(numeros) < 2:
        messagebox.showwarning("Aviso", "Ingrese al menos 2 numeros")
        return

    if min(numeros) < 0:
        messagebox.showwarning("Aviso", "Ingrese numeros enteros positivos")
        return

    boton.config(state=tk.DISABLED)

    pasos = generar_pasos(numeros)
    animar(0, pasos, canvas, salida, boton)


def limpiar(entrada, canvas, salida):
    entrada.delete(0, tk.END)
    entrada.insert(0, "64 25 12 22 11")
    salida.delete("1.0", tk.END)
    dibujar_barras(canvas, [64, 25, 12, 22, 11], -1, False, 0)


def main():
    ventana = tk.Tk()
    ventana.title("Ordenacion Burbuja")

    marco = tk.Frame(ventana)
    marco.pack(pady=10)

    tk.Label(marco, text="Numeros:").grid(row=0, column=0, padx=5)

    entrada = tk.Entry(marco, width=30)
    entrada.grid(row=0, column=1, padx=5)
    entrada.insert(0, "64 25 12 22 11")

    canvas = tk.Canvas(ventana, width=ANCHO, height=ALTO, bg="white", highlightthickness=1, highlightbackground="gray")
    canvas.pack(padx=10, pady=5)

    salida = tk.Text(ventana, width=75, height=14, font=("Consolas", 10))

    boton = tk.Button(marco, text="Ordenar", command=lambda: ejecutar(entrada, canvas, salida, boton))
    boton.grid(row=0, column=2, padx=5)

    tk.Button(marco, text="Limpiar", command=lambda: limpiar(entrada, canvas, salida)).grid(row=0, column=3, padx=5)

    salida.pack(padx=10, pady=10)

    dibujar_barras(canvas, [64, 25, 12, 22, 11], -1, False, 0)

    ventana.mainloop()


main()