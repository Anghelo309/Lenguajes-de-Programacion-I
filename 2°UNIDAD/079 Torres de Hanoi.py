import json
import math
import os
import random
import threading
import time
import tkinter as tk
import tkinter.font as tkfont
from functools import lru_cache

try:
    import pygame
except ImportError:          # El juego funciona aunque pygame no esté instalado
    pygame = None

try:
    import winsound
except ImportError:          # Linux / macOS: el juego funciona sin sonido
    winsound = None

# ======================================================================
#  PALETA  (azul profundo + dorado + neón)
# ======================================================================
FONDO = "#050A1C"
FONDO_PANEL = "#09132E"
CIAN = "#35E0FF"
VIOLETA = "#B27CFF"
DORADO = "#FFC83D"
BLANCO = "#FFFFFF"
TEXTO_SUAVE = "#8FB4E8"
ROJO_CLARO = "#FF6B85"
VERDE_CLARO = "#5CFFB0"

SUELO = "#060E26"
CIELO_BASE = "#0A1B40"

# ======================================================================
#  GEOMETRÍA
# ======================================================================
ANCHO = 800
ALTO = 440
HORIZONTE = 250
BASE_Y = 340
ALTO_TORRE = 230
PASO = 24            # alto del cuerpo de cada disco
RY = 6               # semieje vertical de la elipse (perspectiva)
LEVANTE_Y = BASE_Y - ALTO_TORRE - 26
PANEL_W = 236
POSICIONES = {"A": 150, "B": 400, "C": 650}
COLOR_TORRE = {"A": CIAN, "B": VIOLETA, "C": DORADO}

COLORES = ["#2F7BFF", "#2FA0FF", "#22C7FF", "#25E3C8",
           "#FFD54A", "#FFB52E", "#FF8F3A", "#FF5E7E"]

PENALIZACION_PISTA = 40

ARCHIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "estadisticas_hanoi.json")


# ======================================================================
#  UTILIDADES DE COLOR, SONIDO Y ANIMACIÓN
# ======================================================================
def sonido(freq, ms):
    """Pitido no bloqueante (solo Windows)."""
    if winsound:
        threading.Thread(target=_beep, args=(int(freq), int(ms)), daemon=True).start()


def _beep(freq, ms):
    try:
        winsound.Beep(freq, ms)
    except Exception:
        pass


@lru_cache(maxsize=None)
def _rgb(c):
    c = c.lstrip("#")
    return int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)


@lru_cache(maxsize=None)
def _mezclar(c1, c2, t):
    t = t / 1000.0
    a, b = _rgb(c1), _rgb(c2)
    return "#%02x%02x%02x" % tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def mezclar(c1, c2, t):
    """Mezcla c1 -> c2 con t en [0, 1] (simula transparencia)."""
    return _mezclar(c1, c2, int(round(max(0.0, min(1.0, t)) * 1000)))


def aclarar(c, t):
    return mezclar(c, "#FFFFFF", t)


def oscurecer(c, t):
    return mezclar(c, "#000000", t)


def luminancia(c):
    r, g, b = _rgb(c)
    return (0.299 * r + 0.587 * g + 0.114 * b) / 255


def suave(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def salida(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def rebote(t):
    t = max(0.0, min(1.0, t))
    c1 = 1.70158
    c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2


def color_cielo(y):
    return mezclar("#020512", "#0C2A63", (y / HORIZONTE) ** 1.4)


def color_suelo(y):
    return mezclar("#081633", "#02040E", (y - HORIZONTE) / (ALTO - HORIZONTE))


def elegir_fuente(raiz, candidatos, defecto="Arial"):
    disponibles = set(tkfont.families(raiz))
    for nombre in candidatos:
        if nombre in disponibles:
            return nombre
    return defecto


def puntos_redondo(x1, y1, x2, y2, r):
    r = max(0, min(r, (x2 - x1) / 2, (y2 - y1) / 2))
    return [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
            x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
            x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]


def rect_redondo(cv, x1, y1, x2, y2, r, **kw):
    return cv.create_polygon(puntos_redondo(x1, y1, x2, y2, r), smooth=True, **kw)


def linea_neon(cv, puntos, color, fondo, ancho=3, tags=()):
    """Línea con halo luminoso (capas translúcidas simuladas)."""
    for mult, alfa in ((5.0, 0.07), (3.2, 0.13), (1.9, 0.30)):
        cv.create_line(*puntos, fill=mezclar(fondo, color, alfa), width=ancho * mult,
                       capstyle="round", joinstyle="round", tags=tags)
    cv.create_line(*puntos, fill=color, width=ancho, capstyle="round",
                   joinstyle="round", tags=tags)
    cv.create_line(*puntos, fill=aclarar(color, 0.7), width=max(1, ancho / 3),
                   capstyle="round", joinstyle="round", tags=tags)


def texto_neon(cv, x, y, texto, fuente, color, fondo, tags=(), anchor="center"):
    """Texto con resplandor."""
    for dx, dy, a in ((-2, 0, .14), (2, 0, .14), (0, -2, .14), (0, 2, .14),
                      (-1, -1, .30), (1, 1, .30), (-1, 1, .30), (1, -1, .30)):
        cv.create_text(x + dx, y + dy, text=texto, font=fuente, anchor=anchor,
                       fill=mezclar(fondo, color, a), tags=tags)
    return cv.create_text(x, y, text=texto, font=fuente, fill=color,
                          anchor=anchor, tags=tags)


def degradado_vertical(cv, x1, y1, x2, y2, c1, c2, paso=3, tags=()):
    total = max(1, y2 - y1)
    y = y1
    while y < y2:
        cv.create_rectangle(x1, y, x2, min(y + paso, y2),
                            fill=mezclar(c1, c2, (y - y1) / total),
                            outline="", tags=tags)
        y += paso


def nebulosa(cv, cx, cy, radio, color, alfa_max, base, tags=()):
    pasos = 16
    for k in range(pasos):
        f = (pasos - k) / pasos
        rx = radio * f
        a = alfa_max * ((k + 1) / pasos) ** 1.8
        cv.create_oval(cx - rx, cy - rx * 0.6, cx + rx, cy + rx * 0.6,
                       fill=mezclar(base, color, a), outline="", tags=tags)


def estrella_puntos(cx, cy, radio, razon=0.46):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        r = radio if i % 2 == 0 else radio * razon
        pts += [cx + r * math.cos(ang), cy + r * math.sin(ang)]
    return pts


def hanoi(n, origen, destino, auxiliar, movimientos):
    """Resuelve recursivamente y guarda cada movimiento en la lista."""
    if n == 0:
        return

    hanoi(n - 1, origen, auxiliar, destino, movimientos)
    movimientos.append((n, origen, destino))
    hanoi(n - 1, auxiliar, destino, origen, movimientos)


def formato_tiempo(segundos):
    segundos = int(segundos)
    return f"{segundos // 60:02d}:{segundos % 60:02d}"


# ======================================================================
#  WIDGETS PERSONALIZADOS
# ======================================================================
class BotonNeon(tk.Canvas):
    """Botón con borde neón, brillo al pasar el puntero y efecto de pulsación."""
    MARGEN = 6

    def __init__(self, padre, texto, comando, ancho=120, alto=36, color=CIAN,
                 primario=False, fuente=("Arial", 10, "bold"), fondo=FONDO):
        m = self.MARGEN
        super().__init__(padre, width=ancho + 2 * m, height=alto + 2 * m, bg=fondo,
                         highlightthickness=0, bd=0, cursor="hand2")
        self.texto = texto
        self.comando = comando
        self.ancho = ancho
        self.alto = alto
        self.color = color
        self.primario = primario
        self.fuente = fuente
        self.fondo = fondo
        self.nivel = 0.0
        self.objetivo = 0.0
        self.presionado = False
        self.activo = True
        self._anim = None

        self.bind("<Enter>", self._entrar)
        self.bind("<Leave>", self._salir)
        self.bind("<ButtonPress-1>", self._presionar)
        self.bind("<ButtonRelease-1>", self._soltar)
        self._pintar()

    def _pintar(self):
        self.delete("all")
        m, w, h, n, c = self.MARGEN, self.ancho, self.alto, self.nivel, self.color
        dy = 1 if self.presionado else 0
        x1, y1, x2, y2 = m, m + dy, m + w, m + h + dy
        radio = min(11, h / 2.4)

        if not self.activo:
            borde = mezclar(self.fondo, c, .25)
            relleno = mezclar(self.fondo, FONDO_PANEL, .8)
            txt = mezclar(self.fondo, c, .40)
        elif self.primario:
            borde = aclarar(c, .25 + .35 * n)
            relleno = mezclar(c, "#FFFFFF", .05 + .18 * n)
            txt = "#1A1200"
        else:
            borde = aclarar(c, .10 + .45 * n)
            relleno = mezclar(FONDO_PANEL, c, .10 + .24 * n)
            txt = aclarar(c, .35 + .40 * n)

        if self.activo:
            for e, a in ((5, .05), (3.5, .09), (2, .15)):
                rect_redondo(self, x1 - e, y1 - e, x2 + e, y2 + e, radio + e,
                             fill=mezclar(self.fondo, c, min(.55, a * (.5 + 2.2 * n))),
                             outline="")
        rect_redondo(self, x1, y1, x2, y2, radio, fill=relleno, outline=borde, width=1.5)
        if self.activo:
            brillo = .10 if self.primario else .07
            rect_redondo(self, x1 + 3, y1 + 3, x2 - 3, y1 + h * .46, radio - 2,
                         fill=mezclar(relleno, "#FFFFFF", brillo + .06 * n), outline="")
        self.create_text((x1 + x2) / 2, (y1 + y2) / 2, text=self.texto,
                         fill=txt, font=self.fuente)

    def _entrar(self, _):
        if self.activo:
            self.objetivo = 1.0
            self._arrancar()

    def _salir(self, _):
        self.objetivo = 0.0
        self.presionado = False
        self._arrancar()

    def _presionar(self, _):
        if self.activo:
            self.presionado = True
            self._pintar()

    def _soltar(self, e):
        if not self.activo:
            return
        habia = self.presionado
        self.presionado = False
        self._pintar()
        if habia and 0 <= e.x <= self.winfo_width() and 0 <= e.y <= self.winfo_height():
            self.comando()

    def _arrancar(self):
        if self._anim is None:
            self._paso()

    def _paso(self):
        try:
            d = self.objetivo - self.nivel
            if abs(d) < .02:
                self.nivel = self.objetivo
                self._anim = None
                self._pintar()
                return
            self.nivel += d * .35
            self._pintar()
            self._anim = self.after(16, self._paso)
        except tk.TclError:
            self._anim = None

    def habilitar(self, activo):
        self.activo = activo
        self.nivel = 0.0
        self.objetivo = 0.0
        self.presionado = False
        self.config(cursor="hand2" if activo else "arrow")
        self._pintar()


class DeslizadorNeon(tk.Canvas):
    """Control deslizante con riel luminoso."""

    def __init__(self, padre, minimo=1, maximo=10, valor=5, ancho=190,
                 color=CIAN, fondo=FONDO, fuente=("Arial", 10, "bold")):
        super().__init__(padre, width=ancho, height=38, bg=fondo,
                         highlightthickness=0, bd=0, cursor="hand2")
        self.minimo, self.maximo = minimo, maximo
        self.valor = max(minimo, min(maximo, valor))
        self.color, self.fondo, self.fuente = color, fondo, fuente
        self.x0, self.x1 = 16, ancho - 44
        self.bind("<ButtonPress-1>", self._evento)
        self.bind("<B1-Motion>", self._evento)
        self._pintar()

    def get(self):
        return self.valor

    def set(self, v):
        self.valor = max(self.minimo, min(self.maximo, int(v)))
        self._pintar()

    def _evento(self, e):
        t = (e.x - self.x0) / (self.x1 - self.x0)
        self.set(round(self.minimo + t * (self.maximo - self.minimo)))

    def _pintar(self):
        self.delete("all")
        y = 19
        f = (self.valor - self.minimo) / (self.maximo - self.minimo)
        kx = self.x0 + (self.x1 - self.x0) * f
        c = self.color
        self.create_line(self.x0, y, self.x1, y, fill=mezclar(self.fondo, c, .18),
                         width=6, capstyle="round")
        for i in range(self.minimo, self.maximo + 1):
            tx = self.x0 + (self.x1 - self.x0) * (i - self.minimo) / (self.maximo - self.minimo)
            self.create_oval(tx - 1.5, y - 1.5, tx + 1.5, y + 1.5,
                             fill=mezclar(self.fondo, c, .45 if tx <= kx else .2), outline="")
        if kx > self.x0:
            linea_neon(self, [self.x0, y, kx, y], c, self.fondo, ancho=3)
        for r, a in ((15, .08), (12, .16), (9.5, .30)):
            self.create_oval(kx - r, y - r, kx + r, y + r,
                             fill=mezclar(self.fondo, c, a), outline="")
        self.create_oval(kx - 7, y - 7, kx + 7, y + 7, fill=aclarar(c, .85),
                         outline=c, width=2)
        self.create_text(self.x1 + 26, y, text=str(self.valor), fill=aclarar(c, .4),
                         font=self.fuente)


# ======================================================================
#  JUEGO
# ======================================================================
class TorresHanoi:
    def __init__(self, root):
        self.root = root
        self.root.title("Torres de Hanói")
        self.root.configure(bg=FONDO)
        self.root.resizable(False, False)

        self.ftitulo = elegir_fuente(root, ["Orbitron", "Bahnschrift", "Segoe UI Semibold",
                                            "Trebuchet MS", "DejaVu Sans"])
        self.ftexto = elegir_fuente(root, ["Segoe UI", "Bahnschrift", "Calibri", "DejaVu Sans"])
        self.fnum = elegir_fuente(root, ["Consolas", "Cascadia Mono", "DejaVu Sans Mono"])

        self.datos = self.cargar_estadisticas()
        config = self.datos["config"]

        self.n = 4
        self.num_discos = config["discos"]
        self.vel_inicial = config["velocidad"]
        self.torres = {"A": [], "B": [], "C": []}
        self.historial = []
        self.cola = []
        self.contador = 0
        self.inicio = None
        self.tiempo_final = 0
        self.puntaje = 0
        self.eficiencia = 0
        self.pistas = 0
        self.terminado = False
        self.uso_auto = False
        self.animando = False
        self.after_id = None
        self.arrastre = None
        self.puntero = (0, 0)
        self.pos_press = (0, 0)
        self.hover = None
        self.seleccion = None
        self.sugerencia = None
        self.error = None
        self.sonido_activo = True
        self.audio_disponible = False
        if pygame is not None:
            try:
                pygame.mixer.init()
                self.audio_disponible = True
            except Exception:
                self.audio_disponible = False
        self.botones = []
        self.valores = {}

        # animación
        self.vuelo = None
        self.particulas = []
        self.flash = {}
        self.fuegos_fin = 0
        self.prox_fuego = 0
        self.prog_obj = 0.0
        self.prog_vis = 0.0
        self.msg_color = BLANCO
        self.msg_flash = 0.0
        self.ultimo_seg = None
        self.arcos, self.orbes, self.destellos = [], [], []
        self._bandas = {}
        self.t0 = time.perf_counter()
        self.ultimo = self.t0

        total_w = 14 + ANCHO + 12 + PANEL_W + 14
        self.total_w = total_w
        self.crear_cabecera()

        centro = tk.Frame(root, bg=FONDO)
        centro.pack(padx=14, pady=(0, 4))

        self.canvas = tk.Canvas(centro, width=ANCHO, height=ALTO, bg=FONDO,
                                highlightthickness=0)
        self.canvas.grid(row=0, column=0)
        self.canvas.bind("<ButtonPress-1>", self.presionar)
        self.canvas.bind("<B1-Motion>", self.arrastrar)
        self.canvas.bind("<ButtonRelease-1>", self.soltar)
        self.canvas.bind("<Motion>", self.mover_puntero)
        self.crear_escena()

        self.panel = tk.Canvas(centro, width=PANEL_W, height=ALTO, bg=FONDO,
                               highlightthickness=0)
        self.panel.grid(row=0, column=1, padx=(12, 0))
        self.crear_panel_estadisticas()

        self.crear_controles()
        self.root.bind("<Key>", self.tecla)
        self.root.protocol("WM_DELETE_WINDOW", self.cerrar)
        self.reiniciar()
        self.bucle()

    # ------------------------------------------------------------------
    #  Construcción de la interfaz
    # ------------------------------------------------------------------
    def crear_cabecera(self):
        w = self.total_w
        cv = tk.Canvas(self.root, width=w, height=68, bg=FONDO, highlightthickness=0)
        cv.pack()
        texto_neon(cv, w / 2, 29, "TORRES DE HANÓI", (self.ftitulo, 24, "bold"),
                   DORADO, FONDO)
        cv.create_text(w / 2, 54,
                       text="Arrastre o haga clic en los discos  ·  Teclas: 1/2/3 mover  ·  "
                            "H pista  ·  Z deshacer  ·  R reiniciar  ·  M sonido",
                       fill=TEXTO_SUAVE, font=(self.ftexto, 9))
        for lado in (-1, 1):
            x_ini = w / 2 + lado * 210
            largo = 330
            n = 36
            for i in range(n):
                xa = x_ini + lado * (i * largo / n)
                xb = x_ini + lado * ((i + 1) * largo / n)
                a = (1 - i / n) ** 1.3
                cv.create_line(xa, 30, xb, 30, fill=mezclar(FONDO, CIAN, .75 * a), width=2)
                cv.create_line(xa, 36, xb, 36, fill=mezclar(FONDO, DORADO, .45 * a), width=1)
            cv.create_polygon(x_ini, 24, x_ini + lado * 7, 30, x_ini, 36,
                              x_ini - lado * 7, 30, fill=DORADO, outline="")

    def crear_escena(self):
        """Fondo estático: cielo, nebulosas, estrellas, horizonte y suelo con perspectiva."""
        cv = self.canvas
        rnd = random.Random(7)

        for y in range(0, HORIZONTE, 3):
            cv.create_rectangle(0, y, ANCHO, y + 3, fill=color_cielo(y), outline="", tags="bg")

        nebulosa(cv, 130, 120, 210, "#6A3CFF", .26, color_cielo(120), "bg")
        nebulosa(cv, 700, 95, 190, "#1FB5FF", .22, color_cielo(95), "bg")
        nebulosa(cv, 410, 190, 260, "#2A5CFF", .20, color_cielo(190), "bg")

        # estrellas (algunas titilan)
        self.estrellas = []
        for _ in range(85):
            x, y = rnd.uniform(4, ANCHO - 4), rnd.uniform(4, HORIZONTE - 16)
            s = rnd.choice([0.8, 1.0, 1.0, 1.4])
            i = cv.create_oval(x - s, y - s, x + s, y + s, fill="#8FB4E8", outline="", tags="bg")
            self.estrellas.append((i, rnd.uniform(0, 6.28), rnd.uniform(.8, 3.0)))
        for _ in range(7):
            x, y = rnd.uniform(20, ANCHO - 20), rnd.uniform(14, HORIZONTE - 60)
            for dx, dy in ((9, 0), (0, 9)):
                cv.create_line(x - dx, y - dy, x + dx, y + dy, fill="#7FA6E0", tags="bg")
            cv.create_oval(x - 2, y - 2, x + 2, y + 2, fill="#EAF4FF", outline="", tags="bg")

        # suelo
        for y in range(HORIZONTE, ALTO, 3):
            cv.create_rectangle(0, y, ANCHO, y + 3, fill=color_suelo(y), outline="", tags="bg")

        # resplandor del horizonte
        for k in range(14):
            f = (14 - k) / 14
            rx = 380 * f + 20
            ry = rx * 0.16
            a = .30 * ((k + 1) / 14) ** 2
            col = mezclar("#2A6BFF", DORADO, (k / 13) ** 1.5)
            cv.create_oval(ANCHO / 2 - rx, HORIZONTE - ry, ANCHO / 2 + rx, HORIZONTE + ry,
                           fill=mezclar(color_cielo(HORIZONTE - 2), col, a),
                           outline="", tags="bg")
        linea_neon(cv, [0, HORIZONTE, ANCHO, HORIZONTE], CIAN, "#0C2A63", 1.4, "bg")

        # rejilla en perspectiva
        vx = ANCHO / 2
        for k in range(-18, 19):
            cv.create_line(vx, HORIZONTE, vx + k * 85, ALTO,
                           fill=mezclar(color_suelo(330), CIAN, .22), tags="bg")
        self.rejilla = []
        self.n_rej = 11
        for _ in range(self.n_rej):
            self.rejilla.append(cv.create_line(0, HORIZONTE, ANCHO, HORIZONTE,
                                               fill=SUELO, tags="bg"))

        # rótulos de las torres
        sub = {"A": "ORIGEN", "B": "AUXILIAR", "C": "DESTINO"}
        for nombre, x in POSICIONES.items():
            texto_neon(cv, x, BASE_Y + 56, "TORRE " + nombre,
                       (self.ftitulo, 12, "bold"), COLOR_TORRE[nombre],
                       color_suelo(BASE_Y + 56), "bg")
            cv.create_text(x, BASE_Y + 74, text=sub[nombre],
                           fill=mezclar(SUELO, COLOR_TORRE[nombre], .55),
                           font=(self.ftexto, 8, "bold"), tags="bg")

        # motas de luz flotantes
        self.motas = []
        for _ in range(34):
            x, y = rnd.uniform(0, ANCHO), rnd.uniform(0, ALTO)
            i = cv.create_oval(x - 1.4, y - 1.4, x + 1.4, y + 1.4, fill=CIELO_BASE,
                               outline="", tags="amb")
            self.motas.append({"id": i, "x": x, "y": y, "vy": rnd.uniform(6, 20),
                               "f": rnd.uniform(0, 6.28), "tam": rnd.choice([1.0, 1.4, 1.9])})

        self.crear_hud()

    def crear_hud(self):
        cv = self.canvas
        # esquinas
        for (x, y, dx, dy) in ((8, 8, 1, 1), (ANCHO - 8, 8, -1, 1),
                               (8, ALTO - 8, 1, -1), (ANCHO - 8, ALTO - 8, -1, -1)):
            linea_neon(cv, [x, y + dy * 26, x, y, x + dx * 26, y], DORADO, FONDO, 2, "hud")

        # barra de progreso
        self.pb_x1, self.pb_x2, self.pb_y = 124, ANCHO - 96, 27
        cv.create_text(28, self.pb_y, text="PROGRESO", anchor="w", fill=TEXTO_SUAVE,
                       font=(self.ftexto, 9, "bold"), tags="hud")
        rect_redondo(cv, self.pb_x1 - 3, self.pb_y - 10, self.pb_x2 + 3, self.pb_y + 10, 9,
                     fill=mezclar(FONDO, CIAN, .10), outline="", tags="hud")
        rect_redondo(cv, self.pb_x1, self.pb_y - 7, self.pb_x2, self.pb_y + 7, 7,
                     fill="#07112B", outline=mezclar(FONDO, CIAN, .55), width=1, tags="hud")
        self.pb_glow = rect_redondo(cv, 0, 0, 0, 0, 3, fill=FONDO, outline="", tags="hud")
        self.pb_fill = rect_redondo(cv, 0, 0, 0, 0, 3, fill=CIAN, outline="", tags="hud")
        self.pb_gloss = rect_redondo(cv, 0, 0, 0, 0, 2, fill=CIAN, outline="", tags="hud")
        self.pb_texto = cv.create_text(ANCHO - 28, self.pb_y, text="0%", anchor="e",
                                       fill=DORADO, font=(self.fnum, 11, "bold"), tags="hud")

        # mensaje de estado
        self.msg_sombra = cv.create_text(ANCHO / 2 + 1, ALTO - 17, text="", fill="#000000",
                                         font=(self.ftexto, 11, "bold"), tags="hud")
        self.msg_texto = cv.create_text(ANCHO / 2, ALTO - 18, text="", fill=BLANCO,
                                        font=(self.ftexto, 11, "bold"), tags="hud")

    def crear_panel_estadisticas(self):
        cv = self.panel
        w, h = PANEL_W, ALTO
        for e, a in ((6, .05), (4, .09), (2, .16)):
            rect_redondo(cv, 4 - e, 4 - e, w - 4 + e, h - 4 + e, 16 + e,
                         fill=mezclar(FONDO, DORADO, a), outline="")
        rect_redondo(cv, 4, 4, w - 4, h - 4, 16, fill=FONDO_PANEL,
                     outline=mezclar(FONDO_PANEL, DORADO, .75), width=1.5)
        rect_redondo(cv, 8, 8, w - 8, 52, 12, fill=mezclar(FONDO_PANEL, "#FFFFFF", .04), outline="")

        texto_neon(cv, w / 2, 30, "ESTADÍSTICAS", (self.ftitulo, 13, "bold"), DORADO, FONDO_PANEL)
        self.linea_fade(cv, 20, w - 20, 50, DORADO)

        filas = ["Movimientos", "Tiempo", "Puntaje", "Eficiencia", "Mínimo posible"]
        for i, nombre in enumerate(filas):
            self.agregar_fila(cv, nombre, 78 + i * 34)

        # barra de eficiencia
        self.ef_x1, self.ef_x2, self.ef_y = 20, w - 20, 78 + 3 * 34 + 17
        cv.create_rectangle(self.ef_x1, self.ef_y, self.ef_x2, self.ef_y + 3,
                            fill=mezclar(FONDO_PANEL, CIAN, .15), outline="")
        self.ef_barra = cv.create_rectangle(self.ef_x1, self.ef_y, self.ef_x1, self.ef_y + 3,
                                            fill=VERDE_CLARO, outline="")

        self.lbl_record = cv.create_text(w / 2, 256, text="", fill=DORADO,
                                         font=(self.ftitulo, 11, "bold"))
        self.linea_fade(cv, 20, w - 20, 272, CIAN)

        filas = ["Mejor puntaje", "Mejor tiempo", "Menos movs.", "Partidas ganadas"]
        for i, nombre in enumerate(filas):
            self.agregar_fila(cv, nombre, 298 + i * 33)

    def linea_fade(self, cv, xa, xb, y, color, n=24):
        for i in range(n):
            x1 = xa + (xb - xa) * i / n
            x2 = xa + (xb - xa) * (i + 1) / n
            a = math.sin(math.pi * (i + .5) / n) ** 0.8
            cv.create_line(x1, y, x2, y, fill=mezclar(FONDO_PANEL, color, .85 * a), width=2)

    def agregar_fila(self, cv, nombre, y):
        cv.create_text(20, y, text=nombre.upper(), anchor="w", fill=TEXTO_SUAVE,
                       font=(self.ftexto, 8, "bold"))
        self.valores[nombre] = cv.create_text(PANEL_W - 20, y, text="—", anchor="e",
                                              fill=BLANCO, font=(self.fnum, 12, "bold"))

    def crear_controles(self):
        f, ft = self.ftexto, self.ftitulo

        fila1 = tk.Frame(self.root, bg=FONDO)
        fila1.pack(pady=(2, 0))

        tk.Label(fila1, text="DISCOS", bg=FONDO, fg=TEXTO_SUAVE,
                 font=(f, 9, "bold")).grid(row=0, column=0, padx=(0, 4))
        BotonNeon(fila1, "−", lambda: self.cambiar_discos(-1), 32, 32, CIAN,
                  fuente=(ft, 14, "bold")).grid(row=0, column=1)
        self.lienzo_n = tk.Canvas(fila1, width=40, height=44, bg=FONDO, highlightthickness=0)
        self.lienzo_n.grid(row=0, column=2)
        BotonNeon(fila1, "+", lambda: self.cambiar_discos(1), 32, 32, CIAN,
                  fuente=(ft, 14, "bold")).grid(row=0, column=3, padx=(0, 18))

        tk.Label(fila1, text="VELOCIDAD", bg=FONDO, fg=TEXTO_SUAVE,
                 font=(f, 9, "bold")).grid(row=0, column=4, padx=(0, 2))
        self.velocidad = DeslizadorNeon(fila1, 1, 10, self.vel_inicial, 200, CIAN, FONDO,
                                        (self.fnum, 10, "bold"))
        self.velocidad.grid(row=0, column=5, padx=(0, 14))

        self.crear_boton(fila1, "Resolver (recursivo)", self.resolver, 0, 6, 176, 34,
                         DORADO, primario=True)
        self.crear_boton(fila1, "Deshacer", self.deshacer, 0, 7, 100, 34, CIAN)
        self.crear_boton(fila1, "Reiniciar", self.reiniciar, 0, 8, 100, 34, VIOLETA)

        fila2 = tk.Frame(self.root, bg=FONDO)
        fila2.pack(pady=(0, 10))
        tk.Label(fila2, text="MOVER DISCO SUPERIOR", bg=FONDO, fg=DORADO,
                 font=(f, 9, "bold")).grid(row=0, column=0, padx=(0, 10))
        movimientos = [("A", "B"), ("A", "C"), ("B", "A"),
                       ("B", "C"), ("C", "A"), ("C", "B")]
        for i, (o, d) in enumerate(movimientos):
            self.crear_boton(fila2, o + "  →  " + d,
                             lambda o=o, d=d: self.mover_manual(o, d),
                             0, i + 1, 78, 28, COLOR_TORRE[d], ancho_fuente=10)
        self.crear_boton(fila2, "Pista (H)", self.pista, 0, 7, 90, 28, DORADO,
                         ancho_fuente=10)

    def crear_boton(self, padre, texto, comando, fila, columna, ancho, alto, color,
                    primario=False, ancho_fuente=10):
        boton = BotonNeon(padre, texto, comando, ancho, alto, color, primario,
                          (self.ftexto, ancho_fuente, "bold"))
        boton.grid(row=fila, column=columna, padx=1)
        self.botones.append(boton)
        return boton

    def pintar_numero(self):
        cv = self.lienzo_n
        cv.delete("all")
        texto_neon(cv, 20, 22, str(self.num_discos), (self.fnum, 17, "bold"), DORADO, FONDO)

    def cambiar_discos(self, delta):
        if self.animando:
            return
        nuevo = max(1, min(8, self.num_discos + delta))
        if nuevo != self.num_discos:
            self.num_discos = nuevo
            self.reiniciar()

    def bloquear(self, bloqueado):
        for boton in self.botones:
            if boton.texto != "Reiniciar":
                boton.habilitar(not bloqueado)

    def cerrar(self):
        self.guardar_estadisticas()
        self.detener_musica()
        if self.audio_disponible:
            try:
                pygame.mixer.quit()
            except Exception:
                pass
        self.root.destroy()

    def ruta_musica(self, nombre):
        """Busca el archivo de audio junto al programa."""
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), nombre)

    def detener_musica(self):
        if self.audio_disponible:
            try:
                pygame.mixer.music.stop()
            except Exception:
                pass

    def reproducir_musica_fondo(self):
        """Reproduce en bucle la música normal del juego."""
        if not self.sonido_activo or not self.audio_disponible:
            return
        archivo = self.ruta_musica("musica_fondo.mp3")
        if not os.path.isfile(archivo):
            return
        try:
            pygame.mixer.music.load(archivo)
            pygame.mixer.music.set_volume(0.35)
            pygame.mixer.music.play(-1)
        except Exception:
            pass

    def reproducir_musica_victoria(self):
        """Cambia la música de fondo por la melodía de victoria."""
        if not self.sonido_activo or not self.audio_disponible:
            return
        archivo = self.ruta_musica("musica_victoria.mp3")
        if not os.path.isfile(archivo):
            return
        try:
            pygame.mixer.music.stop()
            pygame.mixer.music.load(archivo)
            pygame.mixer.music.set_volume(0.55)
            pygame.mixer.music.play(0)
        except Exception:
            pass

    # ------------------------------------------------------------------
    #  Estadísticas y configuración guardadas
    # ------------------------------------------------------------------
    def cargar_estadisticas(self):
        try:
            with open(ARCHIVO, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)
        except (OSError, ValueError):
            datos = {}

        if not isinstance(datos, dict):
            datos = {}
        if not isinstance(datos.get("partidas"), int):
            datos["partidas"] = 0
        if not isinstance(datos.get("mejores"), dict):
            datos["mejores"] = {}

        config = datos.get("config")
        if not isinstance(config, dict):
            config = {}
        discos, vel = config.get("discos"), config.get("velocidad")
        config["discos"] = discos if isinstance(discos, int) and 1 <= discos <= 8 else 4
        config["velocidad"] = vel if isinstance(vel, int) and 1 <= vel <= 10 else 5
        datos["config"] = config
        return datos

    def guardar_estadisticas(self):
        self.datos["config"] = {"discos": self.num_discos,
                                "velocidad": self.velocidad.get()}
        try:
            tmp = ARCHIVO + ".tmp"
            with open(tmp, "w", encoding="utf-8") as archivo:
                json.dump(self.datos, archivo, indent=4)
            os.replace(tmp, ARCHIVO)
        except OSError:
            pass

    # ------------------------------------------------------------------
    #  Lógica
    # ------------------------------------------------------------------
    def reiniciar(self):
        self.detener_musica()
        self.reproducir_musica_fondo()
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None

        n = self.num_discos
        self.n = n
        self.torres = {"A": list(range(n, 0, -1)), "B": [], "C": []}
        self.historial = []
        self.cola = []
        self.contador = 0
        self.inicio = None
        self.tiempo_final = 0
        self.puntaje = 0
        self.eficiencia = 0
        self.pistas = 0
        self.terminado = False
        self.uso_auto = False
        self.animando = False
        self.arrastre = None
        self.vuelo = None
        self.hover = None
        self.seleccion = None
        self.sugerencia = None
        self.error = None
        self.fuegos_fin = 0
        self.canvas.delete("fx")
        self.particulas = []
        self.canvas.config(cursor="")
        self.bloquear(False)
        self.pintar_numero()
        self.mensaje("Mueva todos los discos a la torre C.", BLANCO)
        self.refrescar()

    def minimo(self):
        return 2 ** self.n - 1

    def segundos(self):
        if self.inicio is None:
            return 0
        if self.terminado:
            return self.tiempo_final
        return time.perf_counter() - self.inicio

    def mensaje(self, texto, color):
        self.msg_color = color
        self.msg_flash = 1.0
        self.canvas.itemconfig(self.msg_texto, text=texto, fill=aclarar(color, .7))
        self.canvas.itemconfig(self.msg_sombra, text=texto)

    def refrescar(self):
        self.actualizar_estadisticas()
        self.actualizar_progreso()
        self.dibujar()

    def actualizar_progreso(self):
        self.prog_obj = len(self.torres["C"]) * 100 / self.n

    def poner(self, nombre, texto):
        item = self.valores[nombre]
        if self.panel.itemcget(item, "text") != texto:
            self.panel.itemconfig(item, text=texto)
            self.flash[nombre] = 1.0

    def actualizar_estadisticas(self):
        self.poner("Movimientos", str(self.contador))
        self.poner("Tiempo", formato_tiempo(self.segundos()))
        self.poner("Mínimo posible", str(self.minimo()))

        if self.terminado and not self.uso_auto:
            self.poner("Puntaje", str(self.puntaje))
            self.poner("Eficiencia", str(self.eficiencia) + "%")
            ancho = (self.ef_x2 - self.ef_x1) * self.eficiencia / 100
        else:
            self.poner("Puntaje", "—")
            self.poner("Eficiencia", "—")
            ancho = 0
        self.panel.coords(self.ef_barra, self.ef_x1, self.ef_y, self.ef_x1 + ancho, self.ef_y + 3)

        mejor = self.datos["mejores"].get(str(self.n))
        if isinstance(mejor, dict) and {"puntaje", "movimientos", "tiempo"} <= mejor.keys():
            self.poner("Mejor puntaje", str(mejor["puntaje"]))
            self.poner("Mejor tiempo", formato_tiempo(mejor["tiempo"]))
            self.poner("Menos movs.", str(mejor["movimientos"]))
        else:
            self.poner("Mejor puntaje", "—")
            self.poner("Mejor tiempo", "—")
            self.poner("Menos movs.", "—")

        self.poner("Partidas ganadas", str(self.datos["partidas"]))
        self.panel.itemconfig(self.lbl_record, text="RÉCORDS (" + str(self.n) + " DISCOS)")

    def validar(self, origen, destino):
        if origen == destino:
            return "Elija torres distintas."
        if not self.torres[origen]:
            return "La torre " + origen + " está vacía."
        if self.torres[destino] and self.torres[destino][-1] < self.torres[origen][-1]:
            return "No se puede colocar un disco grande sobre uno pequeño."
        return None

    def ocupado(self):
        return self.animando or self.vuelo is not None

    def geometria(self, de, a):
        """Posición (x, y_base) del disco superior de 'de' y de su destino en 'a'."""
        yb0 = BASE_Y - (len(self.torres[de]) - 1) * PASO
        yb1 = BASE_Y - len(self.torres[a]) * PASO
        return (POSICIONES[de], yb0), (POSICIONES[a], yb1)

    def duracion_vuelo(self):
        return max(140, 1000 - 90 * self.velocidad.get()) / 1000.0

    def marcar_error(self, torre):
        self.error = (torre, time.perf_counter() + 0.45)
        self.dibujar()

    def mover_disco(self, origen, destino, desde=None, al_final=None):
        error = self.validar(origen, destino)
        if error:
            self.mensaje(error, ROJO_CLARO)
            self.marcar_error(destino)
            return False

        if self.inicio is None and not self.animando:
            self.inicio = time.perf_counter()

        self.seleccion = None
        self.sugerencia = None

        p0, p1 = self.geometria(origen, destino)
        disco = self.torres[origen].pop()
        self.torres[destino].append(disco)
        self.historial.append((origen, destino))
        self.contador += 1
        self.mensaje("Disco " + str(disco) + ": " + origen + " → " + destino, BLANCO)

        if desde is None:
            self.lanzar_vuelo(disco, destino, p0, p1, "arco", self.duracion_vuelo(),
                              al_final, destino)
        else:
            self.lanzar_vuelo(disco, destino, desde, p1, "directo", 0.22, al_final, destino)
        return True

    def mover_manual(self, origen, destino):
        if self.ocupado() or self.terminado:
            return
        if self.mover_disco(origen, destino, al_final=lambda: self.tras_aterrizar(True)):
            self.refrescar()

    def tras_aterrizar(self, manual):
        self.refrescar()
        self.comprobar_victoria(manual)

    def deshacer(self):
        if self.ocupado() or self.terminado or not self.historial:
            return
        self.seleccion = None
        self.sugerencia = None
        origen, destino = self.historial.pop()
        p0, p1 = self.geometria(destino, origen)
        disco = self.torres[destino].pop()
        self.torres[origen].append(disco)
        self.mensaje("Movimiento deshecho (el movimiento anterior sigue contando).", BLANCO)
        self.lanzar_vuelo(disco, origen, p0, p1, "arco", self.duracion_vuelo(),
                          self.refrescar, origen)
        self.refrescar()

    # ------------------------------------------------------------------
    #  Pista y teclado
    # ------------------------------------------------------------------
    def mejor_movimiento(self):
        """Mejor siguiente movimiento (origen, destino) desde la posición actual."""
        pos = {d: t for t, pila in self.torres.items() for d in pila}

        def mov(k, dest):
            if k == 0:
                return None
            if pos[k] == dest:
                return mov(k - 1, dest)
            aux = ({"A", "B", "C"} - {pos[k], dest}).pop()
            return mov(k - 1, aux) or (pos[k], dest)

        return mov(self.n, "C")

    def pista(self):
        if self.ocupado() or self.terminado:
            return
        m = self.mejor_movimiento()
        if m:
            self.pistas += 1
            self.seleccion = m[0]
            self.sugerencia = m[1]
            self.mensaje("Pista: " + m[0] + " → " + m[1]
                         + "  (−" + str(PENALIZACION_PISTA) + " pts)", DORADO)
            self.dibujar()

    def tecla(self, e):
        k = {"1": "A", "2": "B", "3": "C"}.get(e.keysym, e.keysym.upper())
        if k in ("A", "B", "C"):
            if self.ocupado() or self.terminado:
                return
            if self.seleccion is None:
                if self.torres[k]:
                    self.seleccion = k
                    self.mensaje("Origen " + k + ": elija el destino", CIAN)
                else:
                    self.mensaje("La torre " + k + " está vacía.", ROJO_CLARO)
                    self.marcar_error(k)
            else:
                origen, self.seleccion = self.seleccion, None
                if origen == k:
                    self.mensaje("Selección cancelada.", BLANCO)
                else:
                    self.mover_manual(origen, k)
            self.dibujar()
        elif k == "Z":
            self.deshacer()
        elif k == "R":
            self.reiniciar()
        elif k == "H":
            self.pista()
        elif k == "M":
            self.sonido_activo = not self.sonido_activo
            if self.sonido_activo:
                if self.terminado:
                    self.reproducir_musica_victoria()
                else:
                    self.reproducir_musica_fondo()
            else:
                self.detener_musica()
            self.mensaje("Sonido " + ("activado" if self.sonido_activo else "desactivado"), BLANCO)
        elif k == "ESCAPE":
            self.seleccion = None
            self.sugerencia = None
            self.dibujar()

    # ------------------------------------------------------------------
    #  Victoria
    # ------------------------------------------------------------------
    def comprobar_victoria(self, manual):
        if self.terminado or len(self.torres["C"]) != self.n:
            return

        self.terminado = True
        if self.inicio is not None:
            self.tiempo_final = time.perf_counter() - self.inicio

        self.fuegos_fin = time.perf_counter() + 3.8
        self.prox_fuego = 0
        self.reproducir_musica_victoria()

        if manual and not self.uso_auto:
            self.registrar_partida()
        else:
            self.mensaje("Solución automática completada en " + str(self.contador)
                         + " movimientos (no puntúa).", VERDE_CLARO)
            self.refrescar()

    def registrar_partida(self):
        minimo = self.minimo()
        segundos = int(self.tiempo_final)

        self.eficiencia = min(100, round(minimo * 100 / self.contador))
        self.puntaje = max(0, int(self.n * 1000 * minimo / self.contador
                                  - 5 * segundos - PENALIZACION_PISTA * self.pistas))

        if self.eficiencia >= 100:
            estrellas = 3
        elif self.eficiencia >= 60:
            estrellas = 2
        else:
            estrellas = 1

        clave = str(self.n)
        anterior = self.datos["mejores"].get(clave)
        if not (isinstance(anterior, dict) and
                {"puntaje", "movimientos", "tiempo"} <= anterior.keys()):
            anterior = None
        record = anterior is None or self.puntaje > anterior["puntaje"]

        if anterior is None:
            self.datos["mejores"][clave] = {"puntaje": self.puntaje,
                                            "movimientos": self.contador,
                                            "tiempo": segundos}
        else:
            anterior["puntaje"] = max(anterior["puntaje"], self.puntaje)
            anterior["movimientos"] = min(anterior["movimientos"], self.contador)
            anterior["tiempo"] = min(anterior["tiempo"], segundos)

        self.datos["partidas"] += 1
        self.guardar_estadisticas()

        if self.sonido_activo and not (self.audio_disponible and os.path.isfile(self.ruta_musica("musica_victoria.mp3"))):
            for i, f in enumerate((523, 659, 784, 1047)):
                self.root.after(i * 130, lambda f=f: sonido(f, 120))

        self.mensaje("¡Felicitaciones! Puntaje: " + str(self.puntaje), VERDE_CLARO)
        self.refrescar()
        self.root.after(900, lambda: self.mostrar_felicitaciones(estrellas, record)
                        if self.terminado else None)

    def mostrar_felicitaciones(self, estrellas, record):
        ventana = tk.Toplevel(self.root)
        ventana.title("¡Felicitaciones!")
        ventana.configure(bg=FONDO)
        ventana.resizable(False, False)
        ventana.transient(self.root)

        ancho, alto = 440, 590
        x = self.root.winfo_x() + (self.root.winfo_width() - ancho) // 2
        y = max(0, self.root.winfo_y() + (self.root.winfo_height() - alto) // 2)
        ventana.geometry(str(ancho) + "x" + str(alto) + "+" + str(x) + "+" + str(y))

        cv = tk.Canvas(ventana, width=ancho, height=alto, bg=FONDO, highlightthickness=0)
        cv.pack()
        rnd = random.Random()

        # fondo
        degradado_vertical(cv, 0, 0, ancho, alto, "#040916", "#0C2A63", 4)
        nebulosa(cv, 90, 120, 210, "#6A3CFF", .30, "#07122E")
        nebulosa(cv, 360, 420, 230, "#1FB5FF", .24, "#0A2150")
        for _ in range(70):
            sx, sy = rnd.uniform(4, ancho - 4), rnd.uniform(4, alto - 4)
            s = rnd.choice([.8, 1.0, 1.3])
            cv.create_oval(sx - s, sy - s, sx + s, sy + s,
                           fill=mezclar("#07122E", "#CFE6FF", rnd.uniform(.25, .8)), outline="")

        # confeti (detrás del panel)
        colores_confeti = [DORADO, CIAN, VIOLETA, VERDE_CLARO, "#FF6B85", BLANCO]
        confeti = []
        for _ in range(70):
            c = rnd.choice(colores_confeti)
            tam = rnd.uniform(4, 8)
            item = cv.create_rectangle(0, 0, 0, 0, fill=c, outline="")
            confeti.append({"id": item, "x": rnd.uniform(0, ancho), "y": rnd.uniform(-alto, 0),
                            "vy": rnd.uniform(55, 150), "f": rnd.uniform(1, 3),
                            "p": rnd.uniform(0, 6.28), "tam": tam})

        # marco con brillo
        for e, a in ((7, .05), (5, .09), (3, .16)):
            rect_redondo(cv, 14 - e, 14 - e, ancho - 14 + e, alto - 14 + e, 22 + e,
                         fill="", outline=mezclar("#07122E", DORADO, a * 2.5), width=2)
        rect_redondo(cv, 14, 14, ancho - 14, alto - 14, 22, fill="", outline=DORADO, width=2)

        texto_neon(cv, ancho / 2, 152, "¡FELICITACIONES!", (self.ftitulo, 23, "bold"),
                   DORADO, "#08122E")
        cv.create_text(ancho / 2, 188, text="¡Has resuelto las Torres de Hanói!",
                       fill=BLANCO, font=(self.ftexto, 11))

        if self.eficiencia >= 100:
            cv.create_text(ancho / 2, 214, text="Solución óptima: ¡perfecto!",
                           fill=VERDE_CLARO, font=(self.ftexto, 11, "bold"))
        texto_record = None
        if record:
            texto_record = cv.create_text(ancho / 2, 238, text="¡NUEVO RÉCORD PERSONAL!",
                                          fill=DORADO, font=(self.ftexto, 11, "bold"))

        # tabla en cristal
        top = 262
        datos = [("Discos", str(self.n)),
                 ("Movimientos", str(self.contador) + " (mín. " + str(self.minimo()) + ")"),
                 ("Tiempo", formato_tiempo(self.tiempo_final)),
                 ("Eficiencia", str(self.eficiencia) + "%"),
                 ("Puntaje", str(self.puntaje)),
                 ("Partidas ganadas", str(self.datos["partidas"]))]
        rect_redondo(cv, 40, top, ancho - 40, top + len(datos) * 34 + 14, 14,
                     fill="#0A1634", outline=mezclar("#0A1634", CIAN, .6), width=1.5)
        for i, (nombre, valor) in enumerate(datos):
            yy = top + 25 + i * 34
            cv.create_text(62, yy, text=nombre.upper(), anchor="w", fill=TEXTO_SUAVE,
                           font=(self.ftexto, 9, "bold"))
            cv.create_text(ancho - 62, yy, text=valor, anchor="e", fill=BLANCO,
                           font=(self.fnum, 12, "bold"))
            if i < len(datos) - 1:
                cv.create_line(58, yy + 17, ancho - 58, yy + 17,
                               fill=mezclar("#0A1634", CIAN, .15))

        def jugar_de_nuevo():
            ventana.destroy()
            self.reiniciar()

        fondo_btn = mezclar("#040916", "#0C2A63", 535 / alto)
        b1 = BotonNeon(cv, "Jugar de nuevo", jugar_de_nuevo, 150, 36, DORADO, True,
                       (self.ftexto, 10, "bold"), fondo_btn)
        b2 = BotonNeon(cv, "Cerrar", ventana.destroy, 110, 36, CIAN, False,
                       (self.ftexto, 10, "bold"), fondo_btn)
        cv.create_window(ancho / 2 - 75, 535, window=b1)
        cv.create_window(ancho / 2 + 110, 535, window=b2)

        t_ini = time.perf_counter()
        ultimo = [t_ini]

        def animar():
            try:
                if not ventana.winfo_exists():
                    return
                ahora = time.perf_counter()
                dt = min(.05, ahora - ultimo[0])
                ultimo[0] = ahora
                t = ahora - t_ini

                for p in confeti:
                    p["y"] += p["vy"] * dt
                    p["x"] += math.sin(t * p["f"] + p["p"]) * 26 * dt
                    if p["y"] > alto + 10:
                        p["y"] = -10
                        p["x"] = rnd.uniform(0, ancho)
                    w = p["tam"] * abs(math.cos(t * p["f"] * 2.2 + p["p"])) + 1
                    cv.coords(p["id"], p["x"] - w, p["y"] - p["tam"] / 2,
                              p["x"] + w, p["y"] + p["tam"] / 2)

                cv.delete("estrella")
                for i in range(3):
                    esc = rebote((t - (.25 + .22 * i)) / .5)
                    if esc <= 0.01:
                        continue
                    cx = ancho / 2 + (i - 1) * 84
                    cy = 76 - (14 if i == 1 else 0)
                    radio = (40 if i == 1 else 31) * esc
                    if i < estrellas:
                        pulso = .85 + .15 * math.sin(t * 3 + i)
                        for mult, a in ((1.45, .07), (1.28, .13), (1.14, .24)):
                            cv.create_polygon(estrella_puntos(cx, cy, radio * mult), fill=
                                              mezclar("#0A1D45", DORADO, a * pulso),
                                              outline="", tags="estrella")
                        cv.create_polygon(estrella_puntos(cx, cy, radio), fill=DORADO,
                                          outline=aclarar(DORADO, .6), width=2, tags="estrella")
                        cv.create_polygon(estrella_puntos(cx, cy - radio * .08, radio * .55),
                                          fill=aclarar(DORADO, .45), outline="", tags="estrella")
                    else:
                        cv.create_polygon(estrella_puntos(cx, cy, radio), fill="#0D1A3C",
                                          outline=mezclar("#0D1A3C", CIAN, .5), width=2,
                                          tags="estrella")
                if texto_record is not None:
                    cv.itemconfig(texto_record,
                                  fill=mezclar(DORADO, BLANCO, .5 + .5 * math.sin(t * 5)))
                cv.tag_raise("estrella")
                ventana.after(16, animar)
            except tk.TclError:
                pass

        animar()
        try:
            ventana.update_idletasks()
            ventana.wait_visibility()
            ventana.grab_set()
        except tk.TclError:
            pass

    # ------------------------------------------------------------------
    #  Resolución automática
    # ------------------------------------------------------------------
    def resolver(self):
        if self.ocupado():
            return

        self.reiniciar()
        self.uso_auto = True
        self.cola = []
        hanoi(self.n, "A", "C", "B", self.cola)
        self.animando = True
        self.bloquear(True)
        self.paso()

    def paso(self):
        if not self.cola:
            self.animando = False
            self.after_id = None
            self.bloquear(False)
            self.comprobar_victoria(False)
            return

        _, origen, destino = self.cola.pop(0)
        self.mover_disco(origen, destino, al_final=self.siguiente_paso)
        self.refrescar()

    def siguiente_paso(self):
        self.refrescar()
        self.after_id = self.root.after(30, self.paso)

    # ------------------------------------------------------------------
    #  Puntero: arrastre, clic y cursor
    # ------------------------------------------------------------------
    def torre_cercana(self, x):
        return min(POSICIONES, key=lambda k: abs(POSICIONES[k] - x))

    def ancho_disco(self, disco):
        return 30 + disco * 150 // self.n

    def disco_en(self, px, py):
        """Torre cuyo disco superior está bajo el puntero (o None)."""
        nombre = self.torre_cercana(px)
        pila = self.torres[nombre]
        if not pila:
            return None
        x = POSICIONES[nombre]
        yb = BASE_Y - (len(pila) - 1) * PASO
        mitad = self.ancho_disco(pila[-1]) / 2 + 4
        if abs(px - x) <= mitad and yb - PASO - RY - 4 <= py <= yb + RY + 4:
            return nombre
        return None

    def mover_puntero(self, evento):
        if self.arrastre or self.ocupado() or self.terminado:
            return
        nombre = self.disco_en(evento.x, evento.y)
        if nombre != self.hover:
            self.hover = nombre
            self.canvas.config(cursor="hand2" if nombre else "")
            self.dibujar()

    def presionar(self, evento):
        if self.ocupado() or self.terminado:
            return

        # segundo clic: hay una torre seleccionada y se pulsa otra → mover
        if self.seleccion is not None:
            destino = self.torre_cercana(evento.x)
            if destino != self.seleccion:
                origen, self.seleccion = self.seleccion, None
                self.mover_manual(origen, destino)
                return
            self.seleccion = None
            self.sugerencia = None

        nombre = self.disco_en(evento.x, evento.y)
        if nombre is None:
            self.dibujar()
            return

        pila = self.torres[nombre]
        yb = BASE_Y - (len(pila) - 1) * PASO
        self.arrastre = {"disco": pila[-1], "origen": nombre,
                         "dx": evento.x - POSICIONES[nombre],
                         "dy": evento.y - (yb - PASO / 2)}
        self.hover = None
        self.pos_press = (evento.x, evento.y)
        self.puntero = (evento.x, evento.y)
        self.canvas.config(cursor="fleur")
        self.dibujar()

    def arrastrar(self, evento):
        if self.arrastre:
            self.puntero = (evento.x, evento.y)
            self.dibujar()

    def soltar(self, evento):
        if not self.arrastre:
            return

        origen = self.arrastre["origen"]
        disco = self.arrastre["disco"]
        destino = self.torre_cercana(evento.x)
        cx = evento.x - self.arrastre["dx"]
        yb = evento.y - self.arrastre["dy"] + PASO / 2
        self.arrastre = None
        self.canvas.config(cursor="")

        # clic sin arrastre: selecciona la torre de origen
        if (abs(evento.x - self.pos_press[0]) < 5 and
                abs(evento.y - self.pos_press[1]) < 5):
            self.seleccion = origen
            self.mensaje("Origen " + origen + ": haga clic en la torre de destino", CIAN)
            self.dibujar()
            return

        if destino != origen:
            if self.mover_disco(origen, destino, desde=(cx, yb),
                                al_final=lambda: self.tras_aterrizar(True)):
                self.refrescar()
                return

        # movimiento inválido o soltado en la misma torre: el disco vuelve a su sitio
        pila = self.torres[origen]
        p1 = (POSICIONES[origen], BASE_Y - (len(pila) - 1) * PASO)
        self.lanzar_vuelo(disco, origen, (cx, yb), p1, "directo", 0.26, self.refrescar, None)

    # ------------------------------------------------------------------
    #  Animación de vuelo y partículas
    # ------------------------------------------------------------------
    def lanzar_vuelo(self, disco, pila, p0, p1, tipo, duracion, al_final, efecto):
        self.vuelo = {"disco": disco, "pila": pila, "p0": p0, "p1": p1, "tipo": tipo,
                      "dur": duracion, "t0": time.perf_counter(), "fin": al_final,
                      "efecto": efecto, "pos": p0}
        self.dibujar()

    def pos_vuelo(self, v, t):
        x0, y0 = v["p0"]
        x1, y1 = v["p1"]
        if v["tipo"] == "directo":
            s = salida(t)
            return x0 + (x1 - x0) * s, y0 + (y1 - y0) * s
        lev = min(LEVANTE_Y, y0, y1)
        x = x0 + (x1 - x0) * suave((t - .26) / .48)
        if t < .30:
            y = y0 + (lev - y0) * salida(t / .30)
        elif t < .70:
            y = lev
        else:
            y = lev + (y1 - lev) * ((t - .70) / .30) ** 2
        return x, y

    def emitir(self, tipo, x, y, vx=0.0, vy=0.0, g=0.0, vida=.6, color=CIAN, tam=2.0,
               r0=0, r1=0):
        if len(self.particulas) > 320:
            return
        cv = self.canvas
        if tipo == "anillo":
            item = cv.create_oval(x, y, x, y, outline=color, width=2, tags="fx")
        else:
            item = cv.create_oval(x - tam, y - tam, x + tam, y + tam, fill=color,
                                  outline="", tags="fx")
        self.particulas.append({"k": tipo, "id": item, "x": x, "y": y, "vx": vx, "vy": vy,
                                "g": g, "vida": vida, "t": 0.0, "color": color,
                                "tam": tam, "r0": r0, "r1": r1})

    def actualizar_particulas(self, dt):
        cv = self.canvas
        vivas = []
        for p in self.particulas:
            p["t"] += dt
            if p["t"] >= p["vida"]:
                cv.delete(p["id"])
                continue
            f = 1 - p["t"] / p["vida"]
            if p["k"] == "anillo":
                rx = p["r0"] + (p["r1"] - p["r0"]) * salida(1 - f)
                cv.coords(p["id"], p["x"] - rx, p["y"] - rx * .2, p["x"] + rx, p["y"] + rx * .2)
                cv.itemconfig(p["id"], outline=mezclar(SUELO, p["color"], f),
                              width=1 + 2.5 * f)
            else:
                p["vy"] += p["g"] * dt
                p["x"] += p["vx"] * dt
                p["y"] += p["vy"] * dt
                tam = p["tam"] * (.4 + .6 * f)
                cv.coords(p["id"], p["x"] - tam, p["y"] - tam, p["x"] + tam, p["y"] + tam)
                cv.itemconfig(p["id"], fill=mezclar(CIELO_BASE, p["color"], min(1, f * 1.3)))
            vivas.append(p)
        self.particulas = vivas

    def efecto_aterrizaje(self, torre, pos, disco):
        x = POSICIONES[torre]
        color = COLOR_TORRE[torre]
        self.emitir("anillo", x, BASE_Y, vida=.75, color=color, r0=30, r1=165)
        self.emitir("anillo", x, BASE_Y, vida=.55, color=aclarar(color, .5), r0=20, r1=110)
        ancho = self.ancho_disco(disco)
        col = aclarar(COLORES[(disco - 1) % 8], .45)
        for _ in range(18):
            lado = random.choice((-1, 1))
            self.emitir("punto", pos[0] + lado * random.uniform(0, ancho / 2), pos[1] + RY,
                        vx=lado * random.uniform(30, 150), vy=-random.uniform(60, 230),
                        g=560, vida=random.uniform(.4, .85), color=col,
                        tam=random.uniform(1.4, 2.8))
        if self.sonido_activo and not self.animando:
            sonido(300 + 60 * disco, 60)

    def estallido(self, x, y, color):
        for _ in range(42):
            ang = random.uniform(0, 6.283)
            vel = random.uniform(50, 250)
            c = color if random.random() < .75 else aclarar(color, .6)
            self.emitir("punto", x, y, vx=math.cos(ang) * vel, vy=math.sin(ang) * vel,
                        g=230, vida=random.uniform(.8, 1.5), color=c,
                        tam=random.uniform(1.6, 3.2))

    # ------------------------------------------------------------------
    #  Bucle principal (60 fps aprox.)
    # ------------------------------------------------------------------
    def bucle(self):
        try:
            self._cuadro()
        finally:
            activo = self.vuelo or self.arrastre or self.particulas
            self.root.after(16 if activo else 33, self.bucle)

    def _cuadro(self):
        ahora = time.perf_counter()
        dt = min(.05, ahora - self.ultimo)
        self.ultimo = ahora
        t = ahora - self.t0

        self.animar_ambiente(t, dt)

        # el resalte rojo de error caduca solo
        if self.error and ahora > self.error[1]:
            self.error = None
            self.dibujar()

        v = self.vuelo
        if v:
            avance = (ahora - v["t0"]) / v["dur"]
            if avance >= 1.0:
                self.vuelo = None
                self.hover = None
                if v["efecto"]:
                    self.efecto_aterrizaje(v["efecto"], v["p1"], v["disco"])
                self.dibujar()
                if v["fin"]:
                    v["fin"]()
            else:
                v["pos"] = self.pos_vuelo(v, avance)
                self.dibujar()
                ancho = self.ancho_disco(v["disco"])
                col = aclarar(COLORES[(v["disco"] - 1) % 8], .3)
                for _ in range(2):
                    self.emitir("punto", v["pos"][0] + random.uniform(-ancho, ancho) * .45,
                                v["pos"][1] - PASO / 2 + random.uniform(-4, 6),
                                vx=random.uniform(-14, 14), vy=random.uniform(-10, 24),
                                vida=random.uniform(.25, .5), color=col,
                                tam=random.uniform(1.3, 2.6))

        if self.terminado and self.fuegos_fin and self.fuegos_fin > ahora >= self.prox_fuego:
            self.estallido(random.uniform(110, ANCHO - 110), random.uniform(80, 230),
                           random.choice([DORADO, CIAN, VIOLETA, VERDE_CLARO, BLANCO]))
            self.prox_fuego = ahora + random.uniform(.15, .38)

        self.actualizar_particulas(dt)

    def animar_ambiente(self, t, dt):
        cv = self.canvas

        for _ in range(16):
            i, fase, vel = random.choice(self.estrellas)
            b = .30 + .70 * (.5 + .5 * math.sin(t * vel + fase))
            cv.itemconfig(i, fill=mezclar("#0A1636", "#D6EBFF", b))

        desp = (t * .16) % 1
        for k, item in enumerate(self.rejilla):
            f = (k + desp) / self.n_rej
            y = HORIZONTE + (ALTO - HORIZONTE) * f ** 2
            cv.coords(item, 0, y, ANCHO, y)
            cv.itemconfig(item, fill=mezclar(color_suelo(y), CIAN, .10 + .50 * f))

        for m in self.motas:
            m["y"] -= m["vy"] * dt
            m["x"] += math.sin(t * .7 + m["f"]) * 8 * dt
            if m["y"] < -4:
                m["y"] = ALTO + 4
            s = m["tam"]
            cv.coords(m["id"], m["x"] - s, m["y"] - s, m["x"] + s, m["y"] + s)
            b = .25 + .55 * (.5 + .5 * math.sin(t * 1.6 + m["f"]))
            cv.itemconfig(m["id"], fill=mezclar(CIELO_BASE, CIAN, b))

        for item, a0, vel in self.arcos:
            cv.itemconfig(item, start=(a0 + t * vel) % 360)

        for k, (item, color, a) in enumerate(self.orbes):
            pulso = .78 + .22 * math.sin(t * 2.6 + k)
            cv.itemconfig(item, fill=mezclar(CIELO_BASE, color, min(1.0, a * pulso)))

        for item, x, ytop, off in self.destellos:
            ph = (t * .42 + off) % 1
            yc = BASE_Y - ph * ALTO_TORRE
            ya = max(ytop, yc - 22)
            yb = min(BASE_Y, yc)
            cv.coords(item, x, ya, x, yb)

        # barra de progreso suave
        if abs(self.prog_obj - self.prog_vis) > .05:
            self.prog_vis += (self.prog_obj - self.prog_vis) * min(1.0, dt * 7)
            if abs(self.prog_obj - self.prog_vis) <= .05:
                self.prog_vis = self.prog_obj
            self.actualizar_barra()
        elif self.prog_vis != self.prog_obj:
            self.prog_vis = self.prog_obj
            self.actualizar_barra()
        elif not getattr(self, "_barra_lista", False):
            self._barra_lista = True
            self.actualizar_barra()

        # destellos en las cifras que cambian
        for nombre in list(self.flash):
            f = self.flash[nombre] - dt * 2.2
            if f <= 0:
                del self.flash[nombre]
                self.panel.itemconfig(self.valores[nombre], fill=BLANCO)
            else:
                self.flash[nombre] = f
                self.panel.itemconfig(self.valores[nombre], fill=mezclar(BLANCO, DORADO, f))

        if self.msg_flash > 0:
            self.msg_flash = max(0.0, self.msg_flash - dt * 2.5)
            cv.itemconfig(self.msg_texto, fill=mezclar(self.msg_color, BLANCO, self.msg_flash * .7))

        # cronómetro
        if self.inicio is not None and not self.terminado:
            texto = formato_tiempo(self.segundos())
            if texto != self.ultimo_seg:
                self.ultimo_seg = texto
                self.poner("Tiempo", texto)

    def actualizar_barra(self):
        cv = self.canvas
        f = self.prog_vis / 100
        x1 = self.pb_x1
        x2 = self.pb_x1 + (self.pb_x2 - self.pb_x1) * f
        y = self.pb_y
        cv.itemconfig(self.pb_texto, text=str(int(round(self.prog_vis))) + "%")
        if x2 - x1 < 8:
            for item in (self.pb_glow, self.pb_fill, self.pb_gloss):
                cv.itemconfig(item, state="hidden")
            return
        color = mezclar(CIAN, DORADO, f)
        cv.coords(self.pb_glow, *puntos_redondo(x1 - 2, y - 9, x2 + 2, y + 9, 8))
        cv.coords(self.pb_fill, *puntos_redondo(x1, y - 5, x2, y + 5, 5))
        cv.coords(self.pb_gloss, *puntos_redondo(x1 + 3, y - 4, x2 - 3, y - .5, 2))
        cv.itemconfig(self.pb_glow, state="normal", fill=mezclar(FONDO, color, .22))
        cv.itemconfig(self.pb_fill, state="normal", fill=color)
        cv.itemconfig(self.pb_gloss, state="normal", fill=aclarar(color, .55))

    # ------------------------------------------------------------------
    #  Dibujo
    # ------------------------------------------------------------------
    def bandas_disco(self, color, nb=12):
        b = self._bandas.get(color)
        if b is None:
            b = []
            for i in range(nb):
                u = -1 + (2 * i + 1) / nb
                d = u + .38
                br = 1.12 - .40 * d * d
                b.append(aclarar(color, (br - 1) * 2.2) if br >= 1 else oscurecer(color, 1 - br))
            self._bandas[color] = b
        return b

    def dibujar_disco(self, cx, yb, disco, aura=False):
        """Cilindro 3D con sombreado, tapa elíptica, agujero y brillo."""
        cv = self.canvas
        w = self.ancho_disco(disco)
        r = w / 2
        color = COLORES[(disco - 1) % 8]
        bandas = self.bandas_disco(color)
        nb = len(bandas)
        yt = yb - PASO

        if aura:
            for e, a in ((16, .07), (11, .12), (6, .20)):
                cv.create_oval(cx - r - e, yt - RY - e, cx + r + e, yb + RY + e,
                               fill=mezclar(CIELO_BASE, color, a), outline="", tags="juego")

        # cuerpo (bandas verticales para simular luz sobre un cilindro)
        for i in range(nb):
            u1 = -1 + 2 * i / nb
            u2 = -1 + 2 * (i + 1) / nb
            x1, x2 = cx + u1 * r, cx + u2 * r
            y1b = yb + RY * math.sqrt(max(0, 1 - u1 * u1))
            y2b = yb + RY * math.sqrt(max(0, 1 - u2 * u2))
            cv.create_polygon(x1, yt, x2, yt, x2, y2b, x1, y1b,
                              fill=bandas[i], outline=bandas[i], tags="juego")

        # borde inferior y destello vertical
        pts = []
        for k in range(15):
            u = -1 + 2 * k / 14
            pts += [cx + u * r, yb + RY * math.sqrt(max(0, 1 - u * u))]
        cv.create_line(*pts, fill=oscurecer(color, .5), width=1.5, tags="juego")
        gx = cx - r * .52
        cv.create_line(gx, yt + 4, gx, yb - 2, fill=aclarar(color, .55), width=2, tags="juego")

        # tapa superior
        cv.create_oval(cx - r - 2, yt - RY - 1, cx + r + 2, yt + RY + 1, fill="",
                       outline=mezclar(CIELO_BASE, color, .38), width=3, tags="juego")
        cv.create_oval(cx - r, yt - RY, cx + r, yt + RY, fill=aclarar(color, .18),
                       outline=aclarar(color, .65), width=1.2, tags="juego")
        cv.create_oval(cx - r * .86, yt - RY * .72, cx + r * .86, yt + RY * .72,
                       fill=aclarar(color, .34), outline="", tags="juego")
        cv.create_oval(cx - 7, yt - 2.6, cx + 7, yt + 2.6, fill="#050A1C",
                       outline=oscurecer(color, .3), tags="juego")

        # número con sombra
        ycen = yb - PASO / 2 + 1
        claro = luminancia(color) > .62
        cv.create_text(cx + 1, ycen + 1, text=str(disco), fill=oscurecer(color, .65) if not claro
                       else aclarar(color, .5), font=(self.fnum, 10, "bold"), tags="juego")
        cv.create_text(cx, ycen, text=str(disco), fill="#1A1200" if claro else BLANCO,
                       font=(self.fnum, 10, "bold"), tags="juego")

    def dibujar_pad(self, x, color, fuerte):
        cv = self.canvas
        y, rx, ry, esp = BASE_Y, 122, 24, 9
        lado = "#040A1C"
        for e, a in ((24, .05), (16, .08), (10, .12), (5, .18)):
            cv.create_oval(x - rx - e, y - ry - e * .45, x + rx + e, y + ry + e * .45 + esp,
                           fill=mezclar(SUELO, color, a * (1.9 if fuerte else 1.0)),
                           outline="", tags="juego")
        cv.create_oval(x - rx, y - ry + esp, x + rx, y + ry + esp, fill=lado,
                       outline=mezclar(lado, color, .5), tags="juego")
        cv.create_rectangle(x - rx, y, x + rx, y + esp, fill=lado, outline="", tags="juego")
        cv.create_arc(x - rx, y - ry + esp, x + rx, y + ry + esp, start=180, extent=180,
                      style="arc", outline=mezclar(lado, color, .65), width=2, tags="juego")
        cv.create_oval(x - rx, y - ry, x + rx, y + ry, fill="#08142F", outline=color,
                       width=2, tags="juego")
        for f, a in ((.80, .45), (.52, .25)):
            cv.create_oval(x - rx * f, y - ry * f, x + rx * f, y + ry * f, fill="",
                           outline=mezclar("#08142F", color, a), tags="juego")
        for k in range(3):
            item = cv.create_arc(x - rx * .9, y - ry * .9, x + rx * .9, y + ry * .9,
                                 start=k * 120, extent=44, style="arc",
                                 outline=aclarar(color, .35), width=3, tags="juego")
            self.arcos.append((item, k * 120, 34 + k * 9))
        cv.create_oval(x - 28, y - 5.5, x + 28, y + 5.5,
                       fill=mezclar("#08142F", color, .50 if fuerte else .26),
                       outline="", tags="juego")

    def dibujar_haz(self, x, color):
        cv = self.canvas
        ytop = BASE_Y - ALTO_TORRE - 10
        for i in range(-13, 13):
            dx = i * 8
            a = .17 * math.exp(-(dx / 56) ** 2)
            cv.create_rectangle(x + dx, ytop, x + dx + 8, BASE_Y,
                                fill=mezclar(CIELO_BASE, color, a), outline="", tags="juego")

    def dibujar_torre(self, nombre, x, realce):
        cv = self.canvas
        color = COLOR_TORRE[nombre]
        self.dibujar_pad(x, realce or color, realce is not None)
        if realce:
            self.dibujar_haz(x, realce)

        ytop = BASE_Y - ALTO_TORRE
        linea_neon(cv, [x, BASE_Y, x, ytop], color, CIELO_BASE, 3, "juego")

        # destello que sube por el poste
        item = cv.create_line(x, BASE_Y, x, BASE_Y - 10, fill=aclarar(color, .85), width=4,
                              capstyle="round", tags="juego")
        self.destellos.append((item, x, ytop, random.random()))

        # orbe superior
        for r, a in ((19, .07), (14, .16), (9.5, .42)):
            item = cv.create_oval(x - r, ytop - 6 - r, x + r, ytop - 6 + r,
                                  fill=mezclar(CIELO_BASE, color, a), outline="", tags="juego")
            self.orbes.append((item, color, a))
        cv.create_oval(x - 5.5, ytop - 11.5, x + 5.5, ytop - .5, fill=aclarar(color, .85),
                       outline="", tags="juego")

        # discos
        pila = self.torres[nombre]
        for nivel, disco in enumerate(pila):
            es_tope = nivel == len(pila) - 1
            if es_tope and self.vuelo and self.vuelo["pila"] == nombre:
                continue
            if es_tope and self.arrastre and self.arrastre["origen"] == nombre:
                continue
            self.dibujar_disco(x, BASE_Y - nivel * PASO, disco,
                               aura=es_tope and self.hover == nombre)

    def dibujar(self):
        cv = self.canvas
        cv.delete("juego")
        self.arcos, self.orbes, self.destellos = [], [], []

        destino, color_realce = None, None
        if self.arrastre:
            destino = self.torre_cercana(self.puntero[0])
            if destino != self.arrastre["origen"]:
                valido = self.validar(self.arrastre["origen"], destino) is None
                color_realce = VERDE_CLARO if valido else ROJO_CLARO
            else:
                destino = None

        ahora = time.perf_counter()
        for nombre, x in POSICIONES.items():
            realce = color_realce if nombre == destino else None
            if nombre == self.sugerencia:
                realce = DORADO
            if nombre == self.seleccion:
                realce = CIAN
            if self.error and nombre == self.error[0] and ahora < self.error[1]:
                realce = ROJO_CLARO
            self.dibujar_torre(nombre, x, realce)

        # silueta de destino mientras se arrastra
        if self.arrastre and destino and color_realce == VERDE_CLARO:
            gx = POSICIONES[destino]
            gyb = BASE_Y - len(self.torres[destino]) * PASO
            r = self.ancho_disco(self.arrastre["disco"]) / 2
            cv.create_oval(gx - r, gyb - PASO - RY, gx + r, gyb + RY,
                           outline=VERDE_CLARO, dash=(5, 3), width=2, tags="juego")

        # disco en vuelo o arrastrado
        if self.vuelo:
            cx, yb = self.vuelo["pos"]
            self.dibujar_sombra(cx, yb, self.vuelo["disco"])
            self.dibujar_disco(cx, yb, self.vuelo["disco"], aura=True)
        elif self.arrastre:
            px, py = self.puntero
            cx = px - self.arrastre["dx"]
            yb = py - self.arrastre["dy"] + PASO / 2
            self.dibujar_sombra(cx, yb, self.arrastre["disco"])
            self.dibujar_disco(cx, yb, self.arrastre["disco"], aura=True)

        cv.tag_raise("hud")
        cv.tag_raise("fx")

    def dibujar_sombra(self, cx, yb, disco):
        """Sombra en el suelo que se agranda y oscurece al acercarse el disco."""
        alt = max(0.0, min(1.0, (BASE_Y - yb) / ALTO_TORRE))
        r = self.ancho_disco(disco) / 2 * (.55 + .45 * (1 - alt))
        self.canvas.create_oval(cx - r, BASE_Y - 5, cx + r, BASE_Y + 5,
                                fill=mezclar("#08142F", "#000000", .75 * (1 - alt * .6)),
                                outline="", tags="juego")


if __name__ == "__main__":
    ventana = tk.Tk()
    TorresHanoi(ventana)
    ventana.mainloop()