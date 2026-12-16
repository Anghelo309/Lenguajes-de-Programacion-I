# -*- coding: utf-8 -*-
"""
Problema para cachimbos: "El menú del comedor universitario"
- Ingreso por plato
- Ordenamiento burbuja con bandera (ingreso desc, desempate: más unidades)
- Estadísticas
- Búsqueda secuencial (por nombre y primer plato con ingreso < S/ 250)
- Conteo de comparaciones / intercambios / pasadas + 2 escenarios extra
- Prueba de escritorio (paso a paso) y gráficos con tkinter
"""
import tkinter as tk
from tkinter import ttk
import unicodedata

# ----------------------------------------------------------------------
# 1) DATOS (en el orden de la pizarra)
# ----------------------------------------------------------------------
DATOS = [
    (1, "Ají de gallina", 8, 45),
    (2, "Chairo", 5, 60),
    (3, "Trucha frita", 12, 25),
    (4, "Lomo saltado", 10, 50),
    (5, "Sopa de quinua", 4, 70),
    (6, "Pollo broaster", 9, 40),
    (7, "Cuy chactado", 25, 8),
    (8, "Tallarín saltado", 7, 30),
]
UMBRAL = 250


def crear_platos():
    """Punto 1: calcula ingreso = precio x unidades."""
    platos = []
    for orden, nombre, precio, unidades in DATOS:
        platos.append({"orden": orden, "plato": nombre, "precio": precio,
                       "unidades": unidades, "ingreso": precio * unidades})
    return platos


# ----------------------------------------------------------------------
# 2) BURBUJA CON BANDERA (dos criterios)
# ----------------------------------------------------------------------
def debe_ir_despues(a, b):
    """True si 'a' (izquierda) debe ir DESPUÉS de 'b' (derecha)."""
    if a["ingreso"] != b["ingreso"]:
        return a["ingreso"] < b["ingreso"]          # criterio 1: mayor ingreso primero
    return a["unidades"] < b["unidades"]            # criterio 2: más unidades primero


def burbuja_bandera(lista_original):
    lista = [p.copy() for p in lista_original]
    n = len(lista)
    comparaciones = intercambios = pasadas = 0
    log = []   # prueba de escritorio
    log.append("Estado inicial:\n  " + formato_lista(lista))

    for i in range(n - 1):
        pasadas += 1
        hubo_cambio = False                         # BANDERA
        log.append(f"\n=== PASADA {pasadas} (bandera = False) ===")
        for j in range(n - 1 - i):                  # lo ya ordenado al final no se revisa
            comparaciones += 1
            a, b = lista[j], lista[j + 1]
            if debe_ir_despues(a, b):
                lista[j], lista[j + 1] = b, a
                intercambios += 1
                hubo_cambio = True
                motivo = "menor ingreso" if a["ingreso"] != b["ingreso"] else "empate: menos unidades"
                log.append(f"  Comp #{comparaciones:>2}: {a['plato']} ({a['ingreso']}) vs "
                           f"{b['plato']} ({b['ingreso']}) -> INTERCAMBIO [{motivo}]")
            else:
                log.append(f"  Comp #{comparaciones:>2}: {a['plato']} ({a['ingreso']}) vs "
                           f"{b['plato']} ({b['ingreso']}) -> no cambia")
        log.append("  Lista: " + formato_lista(lista))
        if not hubo_cambio:
            log.append(f"  Bandera sigue en False -> la lista ya está ordenada, se detiene.")
            break
        log.append("  Bandera = True -> se hace otra pasada.")
    return lista, comparaciones, intercambios, pasadas, log


def formato_lista(lista):
    return " | ".join(f"{p['plato']}({p['ingreso']})" for p in lista)


# ----------------------------------------------------------------------
# 3) ESTADÍSTICAS
# ----------------------------------------------------------------------
def estadisticas(platos):
    total = sum(p["ingreso"] for p in platos)
    promedio = total / len(platos)
    sobre_prom = [p for p in platos if p["ingreso"] > promedio]
    unidades_tot = sum(p["unidades"] for p in platos)
    mas_vendido = platos[0]
    for p in platos:
        if p["unidades"] > mas_vendido["unidades"]:
            mas_vendido = p
    return total, promedio, sobre_prom, unidades_tot, mas_vendido


# ----------------------------------------------------------------------
# 4) BÚSQUEDA SECUENCIAL
# ----------------------------------------------------------------------
def normalizar(txt):
    txt = unicodedata.normalize("NFD", txt.strip().lower())
    return "".join(c for c in txt if unicodedata.category(c) != "Mn")


def buscar_por_nombre(ranking, nombre):
    """(a) devuelve (puesto, comparaciones); puesto = None si no existe."""
    comps = 0
    for i, p in enumerate(ranking):
        comps += 1
        if normalizar(p["plato"]) == normalizar(nombre):
            return i + 1, comps
    return None, comps


def primero_bajo_umbral(ranking, umbral=UMBRAL):
    """(b) primer plato del ranking con ingreso < umbral."""
    comps = 0
    for i, p in enumerate(ranking):
        comps += 1
        if p["ingreso"] < umbral:
            return i + 1, p, comps
    return None, None, comps


# ----------------------------------------------------------------------
# 5) ESCENARIOS EXTRA
# ----------------------------------------------------------------------
def escenarios(platos):
    ranking, c, s, p, _ = burbuja_bandera(platos)
    ya_ordenado = ranking[:]
    invertido = ranking[::-1]
    res = {"Original (pizarra)": (c, s, p)}
    _, c2, s2, p2, _ = burbuja_bandera(ya_ordenado)
    res["Ya ordenado"] = (c2, s2, p2)
    _, c3, s3, p3, _ = burbuja_bandera(invertido)
    res["Invertido"] = (c3, s3, p3)
    return res


# ----------------------------------------------------------------------
# GRÁFICOS CON CANVAS
# ----------------------------------------------------------------------
def grafico_barras(canvas, etiquetas, valores, titulo, colores=None, lineas=None,
                   w=760, h=360):
    """lineas: lista de (valor, texto, color)."""
    canvas.delete("all")
    mx, my_top, my_bot = 55, 40, 70
    ancho = w - mx - 20
    alto = h - my_top - my_bot
    vmax = max(valores + [v for v, _, _ in (lineas or [])]) * 1.15
    canvas.create_text(w / 2, 18, text=titulo, font=("Arial", 12, "bold"))
    # ejes y marcas
    canvas.create_line(mx, my_top, mx, my_top + alto)
    canvas.create_line(mx, my_top + alto, mx + ancho, my_top + alto)
    for k in range(6):
        v = vmax * k / 5
        y = my_top + alto - alto * k / 5
        canvas.create_line(mx - 4, y, mx, y)
        canvas.create_text(mx - 8, y, text=f"{v:.0f}", anchor="e", font=("Arial", 8))
        canvas.create_line(mx, y, mx + ancho, y, fill="#e5e5e5")
    n = len(valores)
    paso = ancho / n
    for i, (et, v) in enumerate(zip(etiquetas, valores)):
        x0 = mx + i * paso + paso * 0.15
        x1 = mx + (i + 1) * paso - paso * 0.15
        y1 = my_top + alto
        y0 = y1 - alto * v / vmax
        col = colores[i] if colores else "#4a90d9"
        canvas.create_rectangle(x0, y0, x1, y1, fill=col, outline="black")
        canvas.create_text((x0 + x1) / 2, y0 - 8, text=str(v), font=("Arial", 9, "bold"))
        canvas.create_text((x0 + x1) / 2, y1 + 6, text=et.replace(" ", "\n", 1),
                           anchor="n", font=("Arial", 8))
    for valor, texto, color in (lineas or []):
        y = my_top + alto - alto * valor / vmax
        canvas.create_line(mx, y, mx + ancho, y, fill=color, dash=(6, 3), width=2)
        canvas.create_text(mx + ancho, y - 8, text=texto, anchor="e", fill=color,
                           font=("Arial", 9, "bold"))


def grafico_escenarios(canvas, res, w=760, h=360):
    canvas.delete("all")
    mx, my_top, my_bot = 55, 50, 60
    ancho, alto = w - mx - 20, h - my_top - my_bot
    series = ["Comparaciones", "Intercambios", "Pasadas"]
    colores = ["#4a90d9", "#e67e22", "#2ecc71"]
    vmax = max(max(v) for v in res.values()) * 1.15
    canvas.create_text(w / 2, 18, text="Burbuja con bandera: escenarios", font=("Arial", 12, "bold"))
    canvas.create_line(mx, my_top, mx, my_top + alto)
    canvas.create_line(mx, my_top + alto, mx + ancho, my_top + alto)
    for k in range(6):
        v = vmax * k / 5
        y = my_top + alto - alto * k / 5
        canvas.create_text(mx - 8, y, text=f"{v:.0f}", anchor="e", font=("Arial", 8))
        canvas.create_line(mx, y, mx + ancho, y, fill="#e5e5e5")
    grupo = ancho / len(res)
    for g, (nombre, vals) in enumerate(res.items()):
        gx = mx + g * grupo
        bw = grupo * 0.22
        for s, v in enumerate(vals):
            x0 = gx + grupo * 0.1 + s * bw
            y1 = my_top + alto
            y0 = y1 - alto * v / vmax
            canvas.create_rectangle(x0, y0, x0 + bw, y1, fill=colores[s], outline="black")
            canvas.create_text(x0 + bw / 2, y0 - 8, text=str(v), font=("Arial", 9, "bold"))
        canvas.create_text(gx + grupo / 2, my_top + alto + 8, text=nombre, anchor="n",
                           font=("Arial", 9))
    for i, (s, c) in enumerate(zip(series, colores)):
        canvas.create_rectangle(mx + 10 + i * 130, 32, mx + 24 + i * 130, 44, fill=c)
        canvas.create_text(mx + 28 + i * 130, 38, text=s, anchor="w", font=("Arial", 9))


# ----------------------------------------------------------------------
# INTERFAZ
# ----------------------------------------------------------------------
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Menú del comedor universitario")
        self.geometry("820x620")

        self.platos = crear_platos()
        self.ranking, self.comps, self.cambios, self.pasadas, self.log = burbuja_bandera(self.platos)
        self.total, self.prom, self.sobre, self.u_tot, self.top_ventas = estadisticas(self.platos)
        self.esc = escenarios(self.platos)

        nb = ttk.Notebook(self)
        nb.pack(fill="both", expand=True, padx=5, pady=5)
        self.tab_datos(nb)
        self.tab_escritorio(nb)
        self.tab_estadisticas(nb)
        self.tab_busqueda(nb)
        self.tab_graficos(nb)
        self.tab_escenarios(nb)
        self.tab_interpretacion(nb)

    # ---- Pestaña 1: ingresos y ranking
    def tab_datos(self, nb):
        f = ttk.Frame(nb)
        nb.add(f, text="1-2 Ingresos y ranking")
        ttk.Label(f, text="Ingreso de cada plato (orden de la pizarra)",
                  font=("Arial", 11, "bold")).pack(pady=4)
        self._tabla(f, self.platos, ranking=False)
        ttk.Label(f, text="Ranking (burbuja con bandera: mayor ingreso, desempate más unidades)",
                  font=("Arial", 11, "bold")).pack(pady=4)
        self._tabla(f, self.ranking, ranking=True)

    def _tabla(self, parent, datos, ranking):
        cols = ("pos", "plato", "precio", "unid", "ingreso")
        t = ttk.Treeview(parent, columns=cols, show="headings", height=8)
        for c, txt, w in zip(cols, ("Puesto" if ranking else "Orden", "Plato", "Precio (S/)",
                                    "Unidades", "Ingreso (S/)"), (70, 200, 100, 100, 110)):
            t.heading(c, text=txt)
            t.column(c, width=w, anchor="center")
        for i, p in enumerate(datos, 1):
            t.insert("", "end", values=(i if ranking else p["orden"], p["plato"], p["precio"],
                                        p["unidades"], p["ingreso"]))
        t.pack(padx=10, pady=2)

    # ---- Pestaña 2: prueba de escritorio
    def tab_escritorio(self, nb):
        f = ttk.Frame(nb)
        nb.add(f, text="Prueba de escritorio")
        txt = tk.Text(f, font=("Courier New", 9), wrap="none")
        sy = ttk.Scrollbar(f, command=txt.yview)
        sx = ttk.Scrollbar(f, orient="horizontal", command=txt.xview)
        txt.configure(yscrollcommand=sy.set, xscrollcommand=sx.set)
        sy.pack(side="right", fill="y")
        sx.pack(side="bottom", fill="x")
        txt.pack(fill="both", expand=True)
        cab = ["PRUEBA DE ESCRITORIO - Burbuja con bandera",
               "Regla: se intercambia si el de la izquierda tiene MENOR ingreso,",
               "       o igual ingreso pero MENOS unidades.", ""]
        txt.insert("end", "\n".join(cab + self.log))
        txt.insert("end", f"\n\nTOTAL: {self.comps} comparaciones, {self.cambios} intercambios, "
                          f"{self.pasadas} pasadas")
        txt.configure(state="disabled")

    # ---- Pestaña 3: estadísticas
    def tab_estadisticas(self, nb):
        f = ttk.Frame(nb)
        nb.add(f, text="3 Estadísticas")
        nombres = ", ".join(f"{p['plato']} ({p['ingreso']})" for p in self.sobre)
        lineas = [
            f"Ingreso total:            S/ {self.total}",
            f"Ingreso promedio:         S/ {self.prom:.2f}",
            f"Platos sobre el promedio: {len(self.sobre)}  ->  {nombres}",
            f"Unidades totales:         {self.u_tot}",
            f"Plato más vendido:        {self.top_ventas['plato']} ({self.top_ventas['unidades']} unid.)",
            f"Plato que más dinero deja: {self.ranking[0]['plato']} (S/ {self.ranking[0]['ingreso']})",
        ]
        ttk.Label(f, text="\n\n".join(lineas), font=("Courier New", 10),
                  justify="left").pack(padx=20, pady=20, anchor="w")

    # ---- Pestaña 4: búsqueda secuencial
    def tab_busqueda(self, nb):
        f = ttk.Frame(nb)
        nb.add(f, text="4 Búsqueda secuencial")
        self.salida = tk.Text(f, height=18, font=("Courier New", 10))
        top = ttk.Frame(f)
        top.pack(pady=8)
        ttk.Label(top, text="Plato a buscar:").pack(side="left")
        self.entrada = ttk.Entry(top, width=25)
        self.entrada.insert(0, "Lomo saltado")
        self.entrada.pack(side="left", padx=5)
        ttk.Button(top, text="Buscar", command=self.buscar).pack(side="left")
        self.salida.pack(fill="both", expand=True, padx=10, pady=5)

        # resultados fijos del enunciado
        e, ce = buscar_por_nombre(self.ranking, "Lomo saltado")
        n, cn = buscar_por_nombre(self.ranking, "Pizza")
        pos, plato, cb = primero_bajo_umbral(self.ranking)
        self.salida.insert("end",
            f"(a) 'Lomo saltado' (existe): puesto {e}, {ce} comparación(es)\n"
            f"(a) 'Pizza' (no existe):     no encontrado, {cn} comparaciones\n"
            f"(b) Primer plato con ingreso < S/ {UMBRAL}: {plato['plato']} "
            f"(S/ {plato['ingreso']}) en el puesto {pos}, {cb} comparaciones\n"
            f"{'-' * 60}\n")

    def buscar(self):
        nombre = self.entrada.get()
        pos, comps = buscar_por_nombre(self.ranking, nombre)
        if pos:
            self.salida.insert("end", f"'{nombre}': puesto {pos} ({comps} comparaciones)\n")
        else:
            self.salida.insert("end", f"'{nombre}': NO existe ({comps} comparaciones)\n")
        self.salida.see("end")

    # ---- Pestaña 5: gráficos del ranking
    def tab_graficos(self, nb):
        f = ttk.Frame(nb)
        nb.add(f, text="Gráficos")
        c1 = tk.Canvas(f, width=760, height=300, bg="white")
        c1.pack(pady=4)
        nombres = [p["plato"] for p in self.ranking]
        ingresos = [p["ingreso"] for p in self.ranking]
        colores = ["#2ecc71" if v > self.prom else ("#e74c3c" if v < UMBRAL else "#4a90d9")
                   for v in ingresos]
        grafico_barras(c1, nombres, ingresos, "Ingreso por plato (ranking)", colores,
                       [(self.prom, f"Promedio {self.prom:.2f}", "#8e44ad"),
                        (UMBRAL, f"Umbral S/ {UMBRAL}", "#e67e22")], h=300)
        c2 = tk.Canvas(f, width=760, height=300, bg="white")
        c2.pack(pady=4)
        grafico_barras(c2, nombres, [p["unidades"] for p in self.ranking],
                       "Unidades vendidas (en orden del ranking)", h=300)

    # ---- Pestaña 6: escenarios
    def tab_escenarios(self, nb):
        f = ttk.Frame(nb)
        nb.add(f, text="5 Escenarios")
        cols = ("esc", "comp", "cam", "pas")
        t = ttk.Treeview(f, columns=cols, show="headings", height=3)
        for c, txt in zip(cols, ("Escenario", "Comparaciones", "Intercambios", "Pasadas")):
            t.heading(c, text=txt)
            t.column(c, width=160, anchor="center")
        for nombre, (c, s, p) in self.esc.items():
            t.insert("", "end", values=(nombre, c, s, p))
        t.pack(pady=10)
        cv = tk.Canvas(f, width=760, height=360, bg="white")
        cv.pack()
        grafico_escenarios(cv, self.esc)

    # ---- Pestaña 7: interpretación
    def tab_interpretacion(self, nb):
        f = ttk.Frame(nb)
        nb.add(f, text="6 Interpretación")
        mejor = self.ranking[0]
        texto = (
            f"- El plato que más dinero deja es {mejor['plato']} (S/ {mejor['ingreso']}), "
            f"aunque el más vendido es {self.top_ventas['plato']} ({self.top_ventas['unidades']} unid.).\n"
            f"  Confirma que el más vendido no siempre es el más rentable: precio bajo = poco ingreso.\n\n"
            f"- {self.ranking[-1]['plato']} vende pocas unidades ({self.ranking[-1]['unidades']}) pero su "
            f"precio alto lo mantiene cerca\n  del grupo; aun así queda último.\n\n"
            f"- Solo {len(self.sobre)} de 8 platos superan el promedio (S/ {self.prom:.2f}): "
            f"el ingreso está concentrado en pocos platos.\n\n"
            f"- Los desempates (360 y 300) se resolvieron con unidades: más unidades va primero.\n\n"
            f"- Burbuja con bandera: caso mejor (ya ordenado) = {self.esc['Ya ordenado'][0]} comparaciones, "
            f"1 pasada;\n  caso peor (invertido) = {self.esc['Invertido'][0]} comparaciones y "
            f"{self.esc['Invertido'][1]} intercambios. Es O(n) en el mejor caso y O(n²) en el peor.\n\n"
            f"- Búsqueda secuencial: en el mejor caso 1 comparación, en el peor n = 8 "
            f"(cuando el plato no existe)."
        )
        ttk.Label(f, text=texto, font=("Arial", 10), justify="left").pack(padx=15, pady=15, anchor="w")


# ----------------------------------------------------------------------
if __name__ == "__main__":
    # También imprime la prueba de escritorio en consola
    platos = crear_platos()
    ranking, c, s, p, log = burbuja_bandera(platos)
    print("\n".join(log))
    print(f"\nComparaciones={c}  Intercambios={s}  Pasadas={p}")
    App().mainloop()