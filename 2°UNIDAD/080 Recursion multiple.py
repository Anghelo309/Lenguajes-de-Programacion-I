import tkinter as tk
from tkinter import messagebox


class Nodo:
    def __init__(self, n, valor, hijos):
        self.n = n
        self.valor = valor
        self.hijos = hijos
        self.x = 0
        self.y = 0


def construir(n):
    if n <= 2:
        return Nodo(n, n, [])

    izq = construir(n-1)
    der = construir(n-2)

    return Nodo(n, izq.valor + der.valor, [izq, der])


def posicionar(nodo, nivel, contador):
    nodo.y = nivel

    if not nodo.hijos:
        nodo.x = contador[0]
        contador[0] += 1
        return

    for h in nodo.hijos:
        posicionar(h, nivel+1, contador)

    nodo.x = (nodo.hijos[0].x + nodo.hijos[-1].x) / 2


def dibujar_lineas(nodo):
    for h in nodo.hijos:
        lienzo.create_line(
            nodo.px, nodo.py + RADIO,
            h.px, h.py - RADIO,
            fill="#888888", width=2
        )
        dibujar_lineas(h)


def dibujar_nodos(nodo, raiz):
    if nodo is raiz:
        color = "#ffb74d"
    elif not nodo.hijos:
        color = "#a5d6a7"
    else:
        color = "#90caf9"

    lienzo.create_oval(
        nodo.px - RADIO, nodo.py - RADIO,
        nodo.px + RADIO, nodo.py + RADIO,
        fill=color, outline="#333333", width=2
    )
    lienzo.create_text(
        nodo.px, nodo.py,
        text="esc(" + str(nodo.n) + ")\n= " + str(nodo.valor),
        font=("Arial", 8, "bold")
    )

    if not nodo.hijos:
        lienzo.create_text(
            nodo.px, nodo.py + RADIO + 10,
            text="caso base", font=("Arial", 7), fill="#2e7d32"
        )

    for h in nodo.hijos:
        dibujar_nodos(h, raiz)


def asignar_pixeles(nodo):
    nodo.px = MARGEN + nodo.x * DX
    nodo.py = MARGEN + nodo.y * DY

    for h in nodo.hijos:
        asignar_pixeles(h)


def graficar():
    try:
        n = int(entrada.get())
    except ValueError:
        messagebox.showerror("Error", "Ingrese un numero entero")
        return

    if n < 1 or n > 10:
        messagebox.showerror("Error", "n debe estar entre 1 y 10")
        return

    lienzo.delete("all")

    raiz = construir(n)
    posicionar(raiz, 0, [0])
    asignar_pixeles(raiz)

    dibujar_lineas(raiz)
    dibujar_nodos(raiz, raiz)

    lienzo.configure(scrollregion=lienzo.bbox("all"))
    resultado.config(text="Resultado: " + str(raiz.valor))


def limpiar():
    entrada.delete(0, tk.END)
    lienzo.delete("all")
    resultado.config(text="Resultado:")
    entrada.focus()


RADIO = 28
DX = 70
DY = 90
MARGEN = 50

ventana = tk.Tk()
ventana.title("Arbol de recursividad multiple - esc(n)")
ventana.geometry("1000x600")

arriba = tk.Frame(ventana)
arriba.pack(pady=8)

tk.Label(arriba, text="n (1 a 10):", font=("Arial", 11)).grid(row=0, column=0, padx=5)

entrada = tk.Entry(arriba, font=("Arial", 12), justify="center", width=6)
entrada.grid(row=0, column=1, padx=5)
entrada.focus()

tk.Button(arriba, text="Graficar", width=10, command=graficar).grid(row=0, column=2, padx=5)
tk.Button(arriba, text="Limpiar", width=10, command=limpiar).grid(row=0, column=3, padx=5)

resultado = tk.Label(ventana, text="Resultado:", font=("Arial", 13, "bold"))
resultado.pack()

centro = tk.Frame(ventana)
centro.pack(fill="both", expand=True, padx=10, pady=10)

lienzo = tk.Canvas(centro, bg="white")
barra_x = tk.Scrollbar(centro, orient="horizontal", command=lienzo.xview)
barra_y = tk.Scrollbar(centro, orient="vertical", command=lienzo.yview)
lienzo.configure(xscrollcommand=barra_x.set, yscrollcommand=barra_y.set)

barra_x.pack(side="bottom", fill="x")
barra_y.pack(side="right", fill="y")
lienzo.pack(side="left", fill="both", expand=True)

ventana.bind("<Return>", lambda e: graficar())

ventana.mainloop()