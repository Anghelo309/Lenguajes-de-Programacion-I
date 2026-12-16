import tkinter as tk

DATOS = [64, 25, 12, 22, 11]
ANCHO = 640
ALTO = 280


def mostrar_arreglo(numeros):
    return "[" + ", ".join(str(n) for n in numeros) + "]"


def generar_pasos(numeros):
    pasos = []
    n = len(numeros)
    pasada = 1

    pasos.append((numeros[:], -1, -1, f"Numero = {mostrar_arreglo(numeros)}\nPrueba de escritorio:\n"))

    inc = n // 2

    while inc >= 1:
        pasos.append((numeros[:], -1, -1, f"\nINCREMENTO = {inc}\n"))

        for i in range(inc, n):
            clave = numeros[i]
            j = i - inc

            pasos.append((numeros[:], i, -1, f"\nPasada {pasada}: (i={i}) clave={clave}\n"))

            while j >= 0:
                texto = f"\tj={j}:\t{numeros[j]}>{clave}?  "

                if numeros[j] > clave:
                    numeros[j + inc] = numeros[j]
                    texto += f"Si, desplazo\t{mostrar_arreglo(numeros)}\n"
                    pasos.append((numeros[:], i, j, texto))
                    j -= inc
                else:
                    texto += "No\n"
                    pasos.append((numeros[:], i, j, texto))
                    break

            numeros[j + inc] = clave

            texto = f"\tInsertar {clave} en la posicion {j + inc}\n"
            texto += f"\tResultado: {mostrar_arreglo(numeros)}\n"
            pasos.append((numeros[:], j + inc, -1, texto))

            pasada += 1

        pasos.append((numeros[:], -1, -1, f"\nResultado con incremento {inc}: {mostrar_arreglo(numeros)}\n"))

        inc //= 2

    pasos.append((numeros[:], -1, -1, f"\nResultado final: {mostrar_arreglo(numeros)}\n"))

    return pasos


def dibujar_barras(canvas, numeros, actual, j):
    canvas.delete("all")

    n = len(numeros)
    maximo = max(numeros)
    ancho_barra = ANCHO / n
    alto_util = ALTO - 50

    for k in range(n):
        alto = (numeros[k] / maximo) * alto_util
        x1 = k * ancho_barra + 8
        x2 = (k + 1) * ancho_barra - 8
        y1 = ALTO - 10 - alto
        y2 = ALTO - 10

        if k == j:
            color = "#e53935"
        elif k == actual:
            color = "#fbc02d"
        else:
            color = "#42a5f5"

        canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="black")
        canvas.create_text((x1 + x2) / 2, y1 - 10, text=str(numeros[k]), font=("Consolas", 11, "bold"))


def animar(indice, pasos, canvas, salida, boton):
    if indice >= len(pasos):
        boton.config(state=tk.NORMAL)
        return

    arreglo, actual, j, texto = pasos[indice]

    dibujar_barras(canvas, arreglo, actual, j)
    salida.insert(tk.END, texto)
    salida.see(tk.END)

    canvas.after(800, animar, indice + 1, pasos, canvas, salida, boton)


def ejecutar(canvas, salida, boton):
    salida.delete("1.0", tk.END)
    boton.config(state=tk.DISABLED)

    pasos = generar_pasos(DATOS[:])
    animar(0, pasos, canvas, salida, boton)


def limpiar(canvas, salida):
    salida.delete("1.0", tk.END)
    dibujar_barras(canvas, DATOS, -1, -1)


def main():
    ventana = tk.Tk()
    ventana.title("Ordenacion Shell")

    marco = tk.Frame(ventana)
    marco.pack(pady=10)

    tk.Label(marco, text="Numeros: " + ", ".join(str(n) for n in DATOS)).grid(row=0, column=0, padx=5)

    canvas = tk.Canvas(ventana, width=ANCHO, height=ALTO, bg="white", highlightthickness=1, highlightbackground="gray")
    canvas.pack(padx=10, pady=5)

    salida = tk.Text(ventana, width=75, height=16, font=("Consolas", 10))

    boton = tk.Button(marco, text="Ordenar", command=lambda: ejecutar(canvas, salida, boton))
    boton.grid(row=0, column=1, padx=5)

    tk.Button(marco, text="Limpiar", command=lambda: limpiar(canvas, salida)).grid(row=0, column=2, padx=5)

    salida.pack(padx=10, pady=10)

    dibujar_barras(canvas, DATOS, -1, -1)

    ventana.mainloop()


main()