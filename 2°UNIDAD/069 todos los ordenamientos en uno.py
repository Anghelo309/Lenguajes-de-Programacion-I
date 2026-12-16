"""
La empresa "Distribuidora Altiplano" desea ordenar de menor a mayor los sueldos
de sus empleados para generar su reporte de planilla. El programa (interfaz
grafica con Tkinter) permite registrar los sueldos, elegir el metodo de
ordenamiento y mostrar su procedimiento paso a paso (prueba de escritorio).

Entradas:
    - Sueldos de los empleados (separados por espacios o comas)
    - Metodo de ordenamiento (boton o menu)

Salidas:
    - Sueldos originales
    - Grafico de barras animado del proceso de ordenamiento
    - Prueba de escritorio del metodo elegido
    - Sueldos ordenados de menor a mayor
"""

import io
import re
import tkinter as tk
from contextlib import redirect_stdout
from tkinter import font as tkfont
from tkinter import messagebox

llamada = 0
cuadros = []


def registrar(a, comp=(), mov=()):
    cuadros.append((list(a), set(comp), set(mov), False))


def mostrar(a):
    for x in a:
        print(x, end="\t")
    print()


def seleccion(a):
    n = len(a)

    for i in range(n - 1):
        menor = i

        print("\nPasada " + str(i + 1) + ": i=" + str(i) + ", se busca el menor desde la posicion " + str(i))
        print("j\ta[j]\tmenor\ta[j]<menor?")

        for j in range(i + 1, n):
            registrar(a, (j, menor))
            print(str(j) + "\t" + str(a[j]) + "\t" + str(a[menor]) + "\t", end="")

            if a[j] < a[menor]:
                menor = j
                print("Si, nuevo menor=" + str(a[menor]))
            else:
                print("No")

        print("Menor encontrado: " + str(a[menor]) + " (posicion " + str(menor) + ")", end="")

        if menor != i:
            print(" -> intercambio a[" + str(i) + "] con a[" + str(menor) + "]")
        else:
            print(" -> ya esta en su lugar, no hay intercambio")

        a[i], a[menor] = a[menor], a[i]
        registrar(a, (), (i, menor))

        print("Arreglo: " + str(a))


def burbuja(a):
    n = len(a)

    for i in range(n - 1):
        print("\nPasada " + str(i + 1) + ":")
        print("j\ta[j]\ta[j+1]\ta[j]>a[j+1]?\tArreglo")

        for j in range(n - 1 - i):
            registrar(a, (j, j + 1))
            print(str(j) + "\t" + str(a[j]) + "\t" + str(a[j + 1]) + "\t", end="")

            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                registrar(a, (), (j, j + 1))
                print("Si, intercambia\t", end="")
            else:
                print("No\t\t", end="")

            print(a)

        print("Fin de pasada: " + str(a[n - 1 - i]) + " queda en la posicion " + str(n - 1 - i))


def insercion(a):
    for i in range(1, len(a)):
        clave = a[i]
        j = i - 1
        registrar(a, (i,))

        print("\nPasada " + str(i) + ": clave=" + str(clave) + " (posicion " + str(i) + ")")
        print("j\ta[j]\ta[j]>clave?\tAccion")

        while j >= 0 and a[j] > clave:
            print(str(j) + "\t" + str(a[j]) + "\tSi\t\tdesplaza a[" + str(j) + "] a la posicion " + str(j + 1))
            a[j + 1] = a[j]
            registrar(a, (j,), (j + 1,))
            j -= 1

        if j >= 0:
            print(str(j) + "\t" + str(a[j]) + "\tNo\t\tse detiene")
        else:
            print("-\t-\t-\t\tse llego al inicio")

        a[j + 1] = clave
        registrar(a, (), (j + 1,))

        print("Se inserta " + str(clave) + " en la posicion " + str(j + 1))
        print("Arreglo: " + str(a))


def insercion_incremento(a):
    n = len(a)
    salto = n // 2
    paso = 1

    while salto > 0:
        print("\n===== Incremento = " + str(salto) + " =====")

        for i in range(salto, n):
            clave = a[i]
            j = i
            registrar(a, (i,))

            print("\nPasada " + str(paso) + ": clave=" + str(clave) + " (posicion " + str(i) + ")")
            paso += 1
            print("j\ta[j-inc]\ta[j-inc]>clave?\tAccion")

            while j >= salto and a[j - salto] > clave:
                print(str(j) + "\t" + str(a[j - salto]) + "\tSi\t\tdesplaza a[" + str(j - salto) + "] a la posicion " + str(j))
                a[j] = a[j - salto]
                registrar(a, (j - salto,), (j,))
                j -= salto

            if j >= salto:
                print(str(j) + "\t" + str(a[j - salto]) + "\tNo\t\tse detiene")
            else:
                print(str(j) + "\t-\t-\t\tno hay mas elementos a comparar")

            a[j] = clave
            registrar(a, (), (j,))

            print("Se inserta " + str(clave) + " en la posicion " + str(j))
            print("Arreglo: " + str(a))

        salto //= 2


def particion(a, inicio, fin):
    pivote = a[fin]
    i = inicio - 1

    print("\nLlamada " + str(llamada) + ": rango (" + str(inicio) + "," + str(fin) + "), pivote=" + str(pivote))
    print("Subarreglo: " + str(a[inicio:fin + 1]))
    print("j\ta[j]\ta[j]<=pivote?\ti\tAccion\t\tArreglo")

    for j in range(inicio, fin):
        registrar(a, (j, fin))
        print(str(j) + "\t" + str(a[j]) + "\t", end="")

        if a[j] <= pivote:
            i += 1
            a[i], a[j] = a[j], a[i]
            registrar(a, (), (i, j))
            print("Si\t\t" + str(i) + "\tswap(" + str(i) + "," + str(j) + ")\t", end="")
        else:
            print("No\t\t" + str(i) + "\tnada\t\t", end="")

        print(a)

    a[i + 1], a[fin] = a[fin], a[i + 1]
    registrar(a, (), (i + 1,))

    print("Pivote " + str(pivote) + " a la posicion " + str(i + 1) + " (intercambio a[" + str(i + 1) + "] con a[" + str(fin) + "])")
    print("Arreglo: " + str(a))

    return i + 1


def rapido(a, inicio, fin):
    global llamada

    if inicio < fin:
        llamada += 1
        p = particion(a, inicio, fin)

        rapido(a, inicio, p - 1)
        rapido(a, p + 1, fin)
    elif inicio == fin:
        print("\nRango (" + str(inicio) + "," + str(fin) + "): un solo elemento, ya esta ordenado")



COLOR_NORMAL = "#4a90d9"
COLOR_COMP = "#f5a623"
COLOR_MOV = "#d0021b"
COLOR_LISTO = "#2e9e5b"


class Aplicacion:
    def __init__(self, ventana):
        self.ventana = ventana
        self.original = []
        self.cuadros = []
        self.indice = 0
        self.trabajo_id = None
        self.ultimo = None

        ventana.title("Distribuidora Altiplano - Metodos de ordenamiento")
        ventana.geometry("950x820")

        self.crear_menu()
        self.crear_entrada()
        self.crear_botones()
        self.crear_barras()
        self.crear_salida()

    def crear_menu(self):
        barra = tk.Menu(self.ventana)

        archivo = tk.Menu(barra, tearoff=0)
        archivo.add_command(label="Limpiar pantalla", command=self.limpiar)
        archivo.add_separator()
        archivo.add_command(label="Salir", command=self.ventana.destroy)
        barra.add_cascade(label="Archivo", menu=archivo)

        ordenar = tk.Menu(barra, tearoff=0)
        ordenar.add_command(label="Por seleccion", command=lambda: self.ordenar(1))
        ordenar.add_command(label="Burbuja", command=lambda: self.ordenar(2))
        ordenar.add_command(label="Por insercion", command=lambda: self.ordenar(3))
        ordenar.add_command(label="Por insercion con incremento", command=lambda: self.ordenar(4))
        ordenar.add_command(label="Ordenamiento rapido", command=lambda: self.ordenar(5))
        barra.add_cascade(label="Ordenar", menu=ordenar)

        self.ventana.config(menu=barra)

    def crear_entrada(self):
        marco = tk.LabelFrame(self.ventana, text="Sueldos de los empleados")
        marco.pack(fill="x", padx=10, pady=8)

        tk.Label(marco, text="Sueldos (separados por espacios o comas):").pack(side="left", padx=5)

        self.entrada = tk.Entry(marco, width=40)
        self.entrada.pack(side="left", padx=5, pady=5)
        self.entrada.insert(0, "64 25 12 22 11")

        tk.Button(marco, text="Ingresar sueldos", command=self.ingresar).pack(side="left", padx=5)

        self.etiqueta = tk.Label(self.ventana, text="Sueldos cargados: (ninguno)", anchor="w")
        self.etiqueta.pack(fill="x", padx=12)

    def crear_botones(self):
        marco = tk.LabelFrame(self.ventana, text="Metodo de ordenamiento")
        marco.pack(fill="x", padx=10, pady=8)

        textos = ["Por seleccion", "Burbuja", "Por insercion", "Por insercion con incremento", "Ordenamiento rapido"]

        for i in range(5):
            tk.Button(marco, text=textos[i], command=lambda k=i + 1: self.ordenar(k)).pack(side="left", padx=5, pady=5)

        tk.Button(marco, text="Limpiar", command=self.limpiar).pack(side="right", padx=5, pady=5)

    def crear_salida(self):
        marco = tk.Frame(self.ventana)
        marco.pack(fill="both", expand=True, padx=10, pady=8)

        fuente = tkfont.Font(family="Courier", size=10)
        ancho = fuente.measure("0") * 8
        tabulaciones = tuple(ancho * k for k in range(1, 16))

        self.texto = tk.Text(marco, font=fuente, tabs=tabulaciones, wrap="none")
        barra_y = tk.Scrollbar(marco, orient="vertical", command=self.texto.yview)
        barra_x = tk.Scrollbar(marco, orient="horizontal", command=self.texto.xview)
        self.texto.config(yscrollcommand=barra_y.set, xscrollcommand=barra_x.set)

        barra_y.pack(side="right", fill="y")
        barra_x.pack(side="bottom", fill="x")
        self.texto.pack(side="left", fill="both", expand=True)

    def crear_barras(self):
        marco = tk.LabelFrame(self.ventana, text="Visualizacion con barras")
        marco.pack(fill="x", padx=10, pady=8)

        self.lienzo = tk.Canvas(marco, height=230, bg="white", highlightthickness=0)
        self.lienzo.pack(fill="x", padx=5, pady=5)
        self.lienzo.bind("<Configure>", lambda e: self.redibujar())

        controles = tk.Frame(marco)
        controles.pack(fill="x", padx=5, pady=(0, 5))

        tk.Label(controles, text="Velocidad:").pack(side="left")

        self.velocidad = tk.Scale(controles, from_=1, to=10, orient="horizontal", length=140)
        self.velocidad.set(5)
        self.velocidad.pack(side="left", padx=5)

        tk.Button(controles, text="Omitir animacion", command=self.omitir).pack(side="left", padx=5)

        leyenda = tk.Frame(controles)
        leyenda.pack(side="right")

        colores = [("Normal", COLOR_NORMAL), ("Comparando", COLOR_COMP), ("Intercambio", COLOR_MOV), ("Ordenado", COLOR_LISTO)]

        for nombre, color in colores:
            tk.Label(leyenda, text="  ", bg=color).pack(side="left", padx=(8, 2))
            tk.Label(leyenda, text=nombre).pack(side="left")

    def dibujar(self, cuadro):
        lista, comp, mov, listo = cuadro
        self.ultimo = cuadro
        self.lienzo.delete("all")

        n = len(lista)
        ancho = self.lienzo.winfo_width()
        alto = self.lienzo.winfo_height()

        if n == 0 or ancho < 20:
            return

        maximo = max(max(lista), 1)
        ancho_barra = (ancho - 20) / n
        base = alto - 20
        tope = alto - 50

        for k in range(n):
            if listo:
                color = COLOR_LISTO
            elif k in mov:
                color = COLOR_MOV
            elif k in comp:
                color = COLOR_COMP
            else:
                color = COLOR_NORMAL

            altura = max(tope * max(lista[k], 0) / maximo, 2)
            x1 = 10 + k * ancho_barra
            x2 = x1 + ancho_barra - 2

            self.lienzo.create_rectangle(x1, base - altura, x2, base, fill=color, outline="")

            if ancho_barra >= 22:
                self.lienzo.create_text((x1 + x2) / 2, base - altura - 8, text=str(lista[k]), font=("Courier", 9))
                self.lienzo.create_text((x1 + x2) / 2, base + 9, text=str(k), font=("Courier", 8), fill="gray")

    def redibujar(self):
        if self.ultimo is not None:
            self.dibujar(self.ultimo)

    def detener(self):
        if self.trabajo_id is not None:
            self.ventana.after_cancel(self.trabajo_id)
            self.trabajo_id = None

    def reproducir(self):
        if self.indice < len(self.cuadros):
            self.dibujar(self.cuadros[self.indice])
            self.indice += 1

            retraso = int(1100 - self.velocidad.get() * 100)
            self.trabajo_id = self.ventana.after(retraso, self.reproducir)
        else:
            self.trabajo_id = None

    def omitir(self):
        self.detener()

        if len(self.cuadros) > 0:
            self.indice = len(self.cuadros)
            self.dibujar(self.cuadros[-1])

    def ingresar(self):
        partes = [p for p in re.split(r"[,\s]+", self.entrada.get().strip()) if p != ""]

        try:
            datos = [int(p) for p in partes]
        except ValueError:
            messagebox.showerror("Error", "Ingrese solo numeros enteros")
            return

        if len(datos) < 1 or len(datos) > 100:
            messagebox.showerror("Error", "Ingrese entre 1 y 100 sueldos")
            return

        self.original = datos
        self.etiqueta.config(text="Sueldos cargados: " + str(self.original))

        self.detener()
        self.cuadros = []
        self.dibujar((self.original[:], set(), set(), False))

    def limpiar(self):
        self.texto.delete("1.0", "end")

    def ordenar(self, opcion):
        global llamada

        if len(self.original) == 0:
            messagebox.showwarning("Aviso", "Primero debe ingresar los sueldos")
            return

        trabajo = self.original[:]
        n = len(trabajo)
        salida = io.StringIO()

        self.detener()
        cuadros.clear()
        registrar(trabajo)

        with redirect_stdout(salida):
            print("Sueldos originales:")
            mostrar(self.original)

            if opcion == 1:
                print("\n===== PRUEBA DE ESCRITORIO: POR SELECCION =====")
                seleccion(trabajo)
            elif opcion == 2:
                print("\n===== PRUEBA DE ESCRITORIO: BURBUJA =====")
                burbuja(trabajo)
            elif opcion == 3:
                print("\n===== PRUEBA DE ESCRITORIO: POR INSERCION =====")
                insercion(trabajo)
            elif opcion == 4:
                print("\n===== PRUEBA DE ESCRITORIO: POR INSERCION CON INCREMENTO =====")
                insercion_incremento(trabajo)
            else:
                print("\n===== PRUEBA DE ESCRITORIO: ORDENAMIENTO RAPIDO =====")
                llamada = 0
                rapido(trabajo, 0, n - 1)

            print("\nResultado final:")
            mostrar(trabajo)

        cuadros.append((trabajo[:], set(), set(), True))

        self.limpiar()
        self.texto.insert("end", salida.getvalue())
        self.texto.see("1.0")

        self.cuadros = list(cuadros)
        self.indice = 0
        self.reproducir()


ventana = tk.Tk()
Aplicacion(ventana)
ventana.mainloop()