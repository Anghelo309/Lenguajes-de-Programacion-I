import tkinter as tk
from tkinter import ttk, messagebox


class Nodo:
    def __init__(self, llamada, etiqueta):
        self.llamada = llamada
        self.etiqueta = etiqueta
        self.valor = 0
        self.base = False
        self.hijos = []
        self.x = 0
        self.y = 0
        self.px = 0
        self.py = 0


def S(n, etiqueta=""):
    nodo = Nodo(n, etiqueta)
    texto = "S(" + str(n) + ")"

    if etiqueta != "":
        texto = texto + " <- " + etiqueta

    if n < 10:
        nodo.base = True
        nodo.valor = n
        filas.append((len(filas)+1, texto, "Si", "-", "-", "Devuelve " + str(n), str(n), "base"))
        return n, nodo

    q = n // 10
    r = n % 10
    que_hace = "S(S(" + str(q) + ")+" + str(r) + ") -> primero lo de adentro"
    filas.append((len(filas)+1, texto, "No", q, r, que_hace, "Esperar", "espera"))

    interno, hijo1 = S(q)
    suma = interno + r
    valor, hijo2 = S(suma, str(interno) + "+" + str(r))

    nodo.hijos = [hijo1, hijo2]
    nodo.valor = valor

    return valor, nodo


def posicionar(nodo, nivel, contador):
    nodo.y = nivel

    if not nodo.hijos:
        nodo.x = contador[0]
        contador[0] += 1
        return

    for h in nodo.hijos:
        posicionar(h, nivel+1, contador)

    nodo.x = (nodo.hijos[0].x + nodo.hijos[-1].x) / 2


def asignar_pixeles(nodo):
    nodo.px = MARGEN + nodo.x * DX
    nodo.py = MARGEN + nodo.y * DY

    for h in nodo.hijos:
        asignar_pixeles(h)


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
    elif nodo.base:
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
        text="S(" + str(nodo.llamada) + ")\n= " + str(nodo.valor),
        font=("Arial", 8, "bold")
    )

    if nodo.etiqueta != "":
        lienzo.create_text(
            nodo.px, nodo.py - RADIO - 10,
            text="<- " + nodo.etiqueta, font=("Arial", 8), fill="#c62828"
        )

    if nodo.base:
        lienzo.create_text(
            nodo.px, nodo.py + RADIO + 10,
            text="caso base", font=("Arial", 7), fill="#2e7d32"
        )

    for h in nodo.hijos:
        dibujar_nodos(h, raiz)


def calcular():
    texto = entrada.get().strip()

    if not texto.isdigit():
        messagebox.showerror("Error", "Ingrese un codigo entero positivo")
        return

    n = int(texto)

    filas.clear()
    resultado_total, raiz = S(n)

    for f in tabla.get_children():
        tabla.delete(f)

    for f in filas:
        tabla.insert("", "end", values=f[:7], tags=(f[7],))

    lienzo.delete("all")
    posicionar(raiz, 0, [0])
    asignar_pixeles(raiz)
    dibujar_lineas(raiz)
    dibujar_nodos(raiz, raiz)
    lienzo.configure(scrollregion=lienzo.bbox("all"))

    resultado.config(text="Numero de la suerte de " + str(n) + ": " + str(resultado_total))


def limpiar():
    entrada.delete(0, tk.END)
    lienzo.delete("all")
    resultado.config(text="Numero de la suerte:")

    for f in tabla.get_children():
        tabla.delete(f)

    entrada.focus()


RADIO = 30
DX = 80
DY = 95
MARGEN = 60
filas = []

ventana = tk.Tk()
ventana.title("Numero de la suerte - Recursividad")
ventana.geometry("1100x720")

arriba = tk.Frame(ventana)
arriba.pack(pady=8)

tk.Label(arriba, text="Codigo del alumno:", font=("Arial", 11)).grid(row=0, column=0, padx=5)

entrada = tk.Entry(arriba, font=("Arial", 12), justify="center", width=12)
entrada.grid(row=0, column=1, padx=5)
entrada.focus()

tk.Button(arriba, text="Calcular", width=10, command=calcular).grid(row=0, column=2, padx=5)
tk.Button(arriba, text="Limpiar", width=10, command=limpiar).grid(row=0, column=3, padx=5)

resultado = tk.Label(ventana, text="Numero de la suerte:", font=("Arial", 13, "bold"))
resultado.pack()

tk.Label(ventana, text="Prueba de escritorio", font=("Arial", 11, "bold")).pack(pady=(8, 0))

marco_tabla = tk.Frame(ventana)
marco_tabla.pack(fill="x", padx=10, pady=5)

columnas = ("paso", "llamada", "menor", "div", "mod", "hace", "res")
tabla = ttk.Treeview(marco_tabla, columns=columnas, show="headings", height=9)

encabezados = ["Paso", "Llamada", "n<10?", "n/10", "n%10", "Que hace?", "Resultado"]
anchos = [50, 130, 60, 70, 70, 330, 100]

for c, e, a in zip(columnas, encabezados, anchos):
    tabla.heading(c, text=e)
    tabla.column(c, width=a, anchor="center")

tabla.tag_configure("base", background="#e8f5e9")
tabla.tag_configure("espera", background="#e3f2fd")

barra_tabla = tk.Scrollbar(marco_tabla, orient="vertical", command=tabla.yview)
tabla.configure(yscrollcommand=barra_tabla.set)
tabla.pack(side="left", fill="x", expand=True)
barra_tabla.pack(side="right", fill="y")

tk.Label(ventana, text="Representacion grafica (arbol de llamadas)", font=("Arial", 11, "bold")).pack(pady=(8, 0))

centro = tk.Frame(ventana)
centro.pack(fill="both", expand=True, padx=10, pady=10)

lienzo = tk.Canvas(centro, bg="white")
barra_x = tk.Scrollbar(centro, orient="horizontal", command=lienzo.xview)
barra_y = tk.Scrollbar(centro, orient="vertical", command=lienzo.yview)
lienzo.configure(xscrollcommand=barra_x.set, yscrollcommand=barra_y.set)

barra_x.pack(side="bottom", fill="x")
barra_y.pack(side="right", fill="y")
lienzo.pack(side="left", fill="both", expand=True)

ventana.bind("<Return>", lambda e: calcular())

ventana.mainloop()