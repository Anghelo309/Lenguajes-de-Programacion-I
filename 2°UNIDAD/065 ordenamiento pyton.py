import tkinter as tk
from tkinter import ttk, messagebox

N = 5


def generar_pasos(nums):
    a = nums[:]
    pasos = []

    for i in range(N - 1):
        mn = i
        pasos.append({"pasada": i + 1, "i": i, "j": None, "min": mn,
                      "texto": f"Inicio: min = {i} (valor {a[mn]})",
                      "cumple": "", "arr": a[:], "orden": i})

        for j in range(i + 1, N):
            cumple = a[j] < a[mn]
            texto = f"A[{j}]={a[j]} < A[{mn}]={a[mn]}"
            if cumple:
                mn = j
            pasos.append({"pasada": i + 1, "i": i, "j": j, "min": mn,
                          "texto": texto, "cumple": "Si" if cumple else "No",
                          "arr": a[:], "orden": i})

        if mn != i:
            a[i], a[mn] = a[mn], a[i]
            texto = f"Intercambio A[{i}] <-> A[{mn}]"
        else:
            texto = "min = i, sin intercambio"

        pasos.append({"pasada": i + 1, "i": i, "j": None, "min": mn,
                      "texto": texto, "cumple": "", "arr": a[:], "orden": i + 1})

    return pasos


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Prueba de escritorio - Ordenacion por seleccion")
        self.pasos = []
        self.indice = 0
        self.original = []

        # Entrada
        marco = ttk.LabelFrame(root, text="Ingrese 5 numeros")
        marco.pack(fill="x", padx=10, pady=8)

        self.entradas = []
        for k in range(N):
            e = ttk.Entry(marco, width=8, justify="center")
            e.grid(row=0, column=k, padx=6, pady=8)
            self.entradas.append(e)

        ttk.Button(marco, text="Iniciar", command=self.iniciar).grid(row=0, column=N, padx=8)

        # Arreglo visual
        self.marco_arr = ttk.LabelFrame(root, text="Arreglo")
        self.marco_arr.pack(fill="x", padx=10, pady=4)

        self.cajas = []
        self.indices = []
        for k in range(N):
            c = tk.Label(self.marco_arr, text="", width=6, height=2, relief="solid",
                         font=("Arial", 14, "bold"), bg="white")
            c.grid(row=0, column=k, padx=6, pady=(8, 0))
            self.cajas.append(c)
            t = tk.Label(self.marco_arr, text=f"[{k}]")
            t.grid(row=1, column=k, pady=(0, 8))
            self.indices.append(t)

        leyenda = tk.Frame(self.marco_arr)
        leyenda.grid(row=2, column=0, columnspan=N, pady=(0, 6))
        for color, nombre in (("#9ec5fe", "i (posicion)"), ("#ffe69c", "j (compara)"),
                              ("#a3cfbb", "min"), ("#d3d3d3", "ordenado")):
            tk.Label(leyenda, text="  ", bg=color, relief="solid").pack(side="left", padx=(8, 2))
            tk.Label(leyenda, text=nombre).pack(side="left")

        # Estado
        self.estado = tk.StringVar(value="Ingrese los numeros y presione Iniciar.")
        ttk.Label(root, textvariable=self.estado, font=("Arial", 11)).pack(padx=10, pady=4)

        # Botones
        botones = ttk.Frame(root)
        botones.pack(pady=4)
        self.b_sig = ttk.Button(botones, text="Siguiente paso", command=self.siguiente, state="disabled")
        self.b_sig.grid(row=0, column=0, padx=5)
        self.b_todo = ttk.Button(botones, text="Ejecutar todo", command=self.todo, state="disabled")
        self.b_todo.grid(row=0, column=1, padx=5)
        ttk.Button(botones, text="Reiniciar", command=self.reiniciar).grid(row=0, column=2, padx=5)

        # Tabla
        cols = ("paso", "pasada", "i", "j", "comparacion", "cumple", "min", "arreglo")
        titulos = ("Paso", "Pasada", "i", "j", "Comparacion / Accion", "Cumple", "min", "Arreglo")
        anchos = (50, 60, 40, 40, 220, 60, 50, 180)

        self.tabla = ttk.Treeview(root, columns=cols, show="headings", height=12)
        for c, t, w in zip(cols, titulos, anchos):
            self.tabla.heading(c, text=t)
            self.tabla.column(c, width=w, anchor="center")
        self.tabla.pack(fill="both", expand=True, padx=10, pady=8)

    def iniciar(self):
        try:
            nums = [int(e.get()) for e in self.entradas]
        except ValueError:
            messagebox.showerror("Error", "Ingrese 5 numeros enteros validos.")
            return

        self.original = nums
        self.pasos = generar_pasos(nums)
        self.indice = 0
        self.tabla.delete(*self.tabla.get_children())
        self.pintar(nums, None, None, None, 0)
        self.estado.set(f"Arreglo original: {nums}")
        self.b_sig.config(state="normal")
        self.b_todo.config(state="normal")

    def pintar(self, arr, i, j, mn, orden):
        for k in range(N):
            color = "white"
            if k < orden:
                color = "#d3d3d3"
            if k == i:
                color = "#9ec5fe"
            if k == mn and mn is not None:
                color = "#a3cfbb"
            if k == j:
                color = "#ffe69c"
            self.cajas[k].config(text=str(arr[k]), bg=color)

    def siguiente(self):
        if self.indice >= len(self.pasos):
            return

        p = self.pasos[self.indice]
        self.indice += 1

        self.pintar(p["arr"], p["i"], p["j"], p["min"], p["orden"])
        self.tabla.insert("", "end", values=(
            self.indice, p["pasada"], p["i"],
            "" if p["j"] is None else p["j"],
            p["texto"], p["cumple"], p["min"], str(p["arr"])))
        self.tabla.yview_moveto(1)
        self.estado.set(f"Pasada {p['pasada']}: {p['texto']}")

        if self.indice >= len(self.pasos):
            final = self.pasos[-1]["arr"]
            self.pintar(final, None, None, None, N)
            self.estado.set(f"Resultado final: {final}")
            self.b_sig.config(state="disabled")
            self.b_todo.config(state="disabled")

    def todo(self):
        while self.indice < len(self.pasos):
            self.siguiente()

    def reiniciar(self):
        self.pasos = []
        self.indice = 0
        self.tabla.delete(*self.tabla.get_children())
        for e in self.entradas:
            e.delete(0, "end")
        for c in self.cajas:
            c.config(text="", bg="white")
        self.estado.set("Ingrese los numeros y presione Iniciar.")
        self.b_sig.config(state="disabled")
        self.b_todo.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()