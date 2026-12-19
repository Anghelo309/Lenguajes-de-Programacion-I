import os
import tkinter as tk
from tkinter import ttk, messagebox

ARCHIVO = "notas.txt"
AZUL = "#14325C"
GRANATE = "#7A1F2B"
FONDO = "#F5F6F8"
CAMPOS = ["Nombre", "A. Paterno", "A. Materno", "Edad", "Nota"]


# ---------- Manejo del archivo ----------
def cargar():
    lista = []
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8", errors="replace") as f:
            for linea in f:
                datos = linea.rstrip("\n").split(";")
                if len(datos) == 5:
                    lista.append(datos)
    return lista


def guardar_todo(lista):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        for r in lista:
            f.write(";".join(r) + "\n")


# ---------- Funciones del formulario ----------
def pedir_registro():
    datos = [e.get().strip() for e in entradas]
    if not all(datos):
        messagebox.showwarning("Datos incompletos", "Complete todos los campos.")
        return None
    if any(";" in d for d in datos):
        messagebox.showwarning("Dato no válido", "No use el carácter ';'.")
        return None
    try:
        int(datos[3])
        int(datos[4])
    except ValueError:
        messagebox.showwarning("Dato no válido", "Edad y nota deben ser enteros.")
        return None
    return datos


def limpiar():
    for e in entradas:
        e.delete(0, tk.END)
    tabla.selection_remove(tabla.selection())
    entradas[0].focus()


def leer():
    tabla.delete(*tabla.get_children())
    lista = cargar()
    for i, r in enumerate(lista):
        tabla.insert("", tk.END, iid=str(i), values=[i + 1] + r)
    estado.set(f"Total de registros: {len(lista)}")


def seleccionar(evento):
    sel = tabla.selection()
    if not sel:
        return
    registro = cargar()[int(sel[0])]
    for e, dato in zip(entradas, registro):
        e.delete(0, tk.END)
        e.insert(0, dato)


def nuevo_archivo():
    if messagebox.askyesno("Archivo nuevo",
                           "Se borrarán todos los registros. ¿Continuar?"):
        guardar_todo([])
        limpiar()
        leer()


def agregar():
    registro = pedir_registro()
    if registro:
        guardar_todo(cargar() + [registro])
        limpiar()
        leer()


def modificar():
    sel = tabla.selection()
    if not sel:
        messagebox.showinfo("Modificar", "Seleccione un registro de la tabla.")
        return
    registro = pedir_registro()
    if registro:
        lista = cargar()
        lista[int(sel[0])] = registro
        guardar_todo(lista)
        limpiar()
        leer()


def borrar():
    sel = tabla.selection()
    if not sel:
        messagebox.showinfo("Borrar", "Seleccione un registro de la tabla.")
        return
    if messagebox.askyesno("Borrar", "¿Seguro que desea borrar el registro?"):
        lista = cargar()
        del lista[int(sel[0])]
        guardar_todo(lista)
        limpiar()
        leer()


# ---------- Interfaz ----------
ventana = tk.Tk()
ventana.title("Sistema de Registro de Notas")
ventana.geometry("820x560")
ventana.minsize(760, 500)
ventana.configure(bg=FONDO)

estilo = ttk.Style()
estilo.theme_use("clam")
estilo.configure("Treeview", font=("Georgia", 10), rowheight=26)
estilo.configure("Treeview.Heading", font=("Georgia", 10, "bold"),
                 background=AZUL, foreground="white")
estilo.map("Treeview.Heading", background=[("active", AZUL)])
estilo.map("Treeview", background=[("selected", GRANATE)],
           foreground=[("selected", "white")])

cabecera = tk.Frame(ventana, bg=AZUL)
cabecera.pack(fill="x")
tk.Label(cabecera, text="Universidad Nacional del Altiplano", bg=AZUL,
         fg="white", font=("Georgia", 18, "bold")).pack(pady=(12, 0))
tk.Label(cabecera, text="Facultad de Ingeniería Estadística e Informática",
         bg=AZUL, fg="white", font=("Georgia", 11, "italic")).pack(pady=(0, 12))
tk.Frame(ventana, bg=GRANATE, height=4).pack(fill="x")

formulario = tk.LabelFrame(ventana, text=" Datos del estudiante ", bg=FONDO,
                           fg=AZUL, font=("Georgia", 11, "bold"),
                           padx=10, pady=8)
formulario.pack(fill="x", padx=16, pady=10)

entradas = []
for col, campo in enumerate(CAMPOS):
    tk.Label(formulario, text=campo, bg=FONDO,
             font=("Georgia", 10)).grid(row=0, column=col, sticky="w", padx=5)
    entrada = ttk.Entry(formulario, width=8 if col > 2 else 18,
                        font=("Georgia", 10))
    entrada.grid(row=1, column=col, sticky="ew", padx=5)
    formulario.columnconfigure(col, weight=1 if col > 2 else 3)
    entradas.append(entrada)

botones = tk.Frame(ventana, bg=FONDO)
botones.pack(pady=4)
acciones = [("Nuevo archivo", nuevo_archivo), ("Leer", leer),
            ("Agregar", agregar), ("Modificar", modificar),
            ("Borrar", borrar), ("Limpiar", limpiar),
            ("Salir", ventana.destroy)]
for texto, funcion in acciones:
    tk.Button(botones, text=texto, command=funcion, width=12,
              bg=GRANATE if texto in ("Borrar", "Salir") else AZUL,
              fg="white", font=("Georgia", 9), relief="flat",
              cursor="hand2").pack(side="left", padx=3)

estado = tk.StringVar()
tk.Label(ventana, textvariable=estado, bg=FONDO, fg=AZUL,
         font=("Georgia", 10, "italic")).pack(side="bottom", anchor="e",
                                              padx=16, pady=6)

marco = tk.Frame(ventana, bg=FONDO)
marco.pack(fill="both", expand=True, padx=16, pady=(8, 0))
columnas = ["Nro"] + CAMPOS
tabla = ttk.Treeview(marco, columns=columnas, show="headings",
                     selectmode="browse")
for c, ancho in zip(columnas, [50, 180, 150, 150, 70, 70]):
    tabla.heading(c, text=c)
    tabla.column(c, width=ancho,
                 anchor="center" if c in ("Nro", "Edad", "Nota") else "w")
barra = ttk.Scrollbar(marco, orient="vertical", command=tabla.yview)
tabla.configure(yscrollcommand=barra.set)
tabla.pack(side="left", fill="both", expand=True)
barra.pack(side="right", fill="y")
tabla.bind("<<TreeviewSelect>>", seleccionar)

leer()
ventana.mainloop()