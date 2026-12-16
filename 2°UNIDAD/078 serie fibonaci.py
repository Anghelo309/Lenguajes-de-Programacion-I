
import tkinter as tk
from tkinter import messagebox
from functools import lru_cache

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# COLORES DE UNIVERSITARIO
CREMA = "#F5E6C8"
GRANATE = "#800020"
ROJO = "#C8102E"
BLANCO = "#FFFFFF"
OSCURO = "#35101B"


# FUNCION RECURSIVA DE FIBONACCI
@lru_cache(maxsize=None)
def fibo(n):
    if n <= 1:
        return n
    else:
        return fibo(n - 1) + fibo(n - 2)


# FUNCION PARA CALCULAR Y MOSTRAR
def calcular():

    try:
        n = int(entrada.get())

        if n < 0 or n > 30:
            messagebox.showwarning(
                "Aviso",
                "Ingresa un numero entre 0 y 30"
            )
            return

        # CALCULAR SERIE
        numeros = [fibo(i) for i in range(n + 1)]

        # MOSTRAR RESULTADOS
        resultado.config(
            text="SERIE DE FIBONACCI:\n\n" +
            "  -  ".join(map(str, numeros))
        )

        ultimo.config(
            text=f"Fibonacci de {n} = {fibo(n)}"
        )

        # LIMPIAR GRAFICO ANTERIOR
        ax.clear()

        # CREAR GRAFICO DE BARRAS
        barras = ax.bar(
            range(n + 1),
            numeros,
            color=GRANATE,
            edgecolor=ROJO,
            linewidth=1.5
        )

        # MOSTRAR NUMEROS ENCIMA DE CADA BARRA
        ax.bar_label(
            barras,
            labels=[str(x) for x in numeros],
            padding=5,
            fontsize=10,
            fontweight="bold",
            color=GRANATE
        )

        # DAR ESPACIO PARA LOS NUMEROS
        ax.margins(y=0.15)

        # TITULO DEL GRAFICO
        ax.set_title(
            "SERIE DE FIBONACCI",
            color=GRANATE,
            fontsize=13,
            fontweight="bold"
        )

        ax.set_xlabel("Posicion")
        ax.set_ylabel("Valor")

        # COLORES DEL GRAFICO
        ax.set_facecolor(CREMA)
        fig.patch.set_facecolor(CREMA)

        # CUADRICULA
        ax.grid(axis="y", alpha=0.25)
        ax.set_axisbelow(True)

        # ACTUALIZAR GRAFICO
        canvas.draw()

    except ValueError:
        messagebox.showerror(
            "Error",
            "Por favor, ingresa un numero entero."
        )


# VENTANA PRINCIPAL
ventana = tk.Tk()

ventana.title("Fibonacci - Universitario")
ventana.geometry("850x750")
ventana.configure(bg=CREMA)
ventana.resizable(False, False)


# ENCABEZADO
titulo = tk.Label(
    ventana,
    text="UNIVERSITARIO DE DEPORTES",
    font=("Arial", 22, "bold"),
    bg=GRANATE,
    fg=CREMA,
    pady=15
)

titulo.pack(fill="x")


subtitulo = tk.Label(
    ventana,
    text="PROGRAMA DE LA SERIE DE FIBONACCI",
    font=("Arial", 15, "bold"),
    bg=CREMA,
    fg=GRANATE
)

subtitulo.pack(pady=15)


# ENTRADA DE DATOS
tk.Label(
    ventana,
    text="Ingresa un numero entero positivo:",
    font=("Arial", 12, "bold"),
    bg=CREMA,
    fg=OSCURO
).pack()

entrada = tk.Entry(
    ventana,
    font=("Arial", 16),
    justify="center",
    width=15,
    bg=BLANCO,
    fg=GRANATE,
    relief="solid"
)

entrada.pack(pady=10)


# BOTON CALCULAR
boton = tk.Button(
    ventana,
    text="CALCULAR FIBONACCI",
    font=("Arial", 12, "bold"),
    bg=GRANATE,
    fg=CREMA,
    activebackground=ROJO,
    activeforeground=BLANCO,
    command=calcular,
    padx=20,
    pady=10,
    cursor="hand2"
)

boton.pack(pady=10)


# RESULTADOS
resultado = tk.Label(
    ventana,
    text="Aqui aparecera la serie de Fibonacci",
    font=("Arial", 11, "bold"),
    bg=CREMA,
    fg=GRANATE,
    wraplength=780,
    justify="center"
)

resultado.pack(pady=15)


ultimo = tk.Label(
    ventana,
    text="",
    font=("Arial", 14, "bold"),
    bg=CREMA,
    fg=ROJO
)

ultimo.pack(pady=5)


# CREAR GRAFICO
fig, ax = plt.subplots(figsize=(7, 3))

fig.patch.set_facecolor(CREMA)
ax.set_facecolor(CREMA)

canvas = FigureCanvasTkAgg(
    fig,
    master=ventana
)

canvas.get_tk_widget().pack(pady=10)


# PIE DE PAGINA
pie = tk.Label(
    ventana,
    text="GARRA CREMA - SIEMPRE CONTIGO",
    font=("Arial", 12, "bold"),
    bg=GRANATE,
    fg=CREMA,
    pady=12
)

pie.pack(side="bottom", fill="x")


# INICIAR PROGRAMA
ventana.mainloop()
