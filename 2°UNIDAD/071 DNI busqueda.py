import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

N = 5

filas = []
ultimo = None


def leer_registros():
    registros = []
    for i in range(N):
        dni = filas[i][0].get().strip()
        paterno = filas[i][1].get().strip()
        materno = filas[i][2].get().strip()

        if dni == "" or paterno == "" or materno == "":
            messagebox.showwarning("Aviso", "Complete todos los campos del registro " + str(i))
            return None
        if not dni.isdigit() or len(dni) != 8:
            messagebox.showerror("Error", "El DNI del registro " + str(i) + " debe tener 8 digitos")
            return None

        registros.append([dni, paterno, materno])
    return registros


def buscar():
    global ultimo
    registros = leer_registros()
    if registros is None:
        return

    buscado = entry_buscar.get().strip()
    if buscado == "":
        messagebox.showwarning("Aviso", "Ingrese el apellido paterno a buscar")
        return

    coincidencias = []
    resultado = ""
    for i in range(N):
        if buscado.lower() == registros[i][1].lower():
            coincidencias.append((i, i + 1, registros[i]))
            resultado += "Registro encontrado\n"
            resultado += "Indice: " + str(i) + "\n"
            resultado += "Iteracion: " + str(i + 1) + "\n"
            resultado += "Contenido: DNI " + registros[i][0] + " | " + registros[i][1] + " " + registros[i][2] + "\n\n"

    if len(coincidencias) == 0:
        resultado = "Apellido paterno no encontrado"

    lbl_resultado.config(text=resultado)
    ultimo = (registros, buscado, coincidencias)


def guardar_pdf():
    if ultimo is None:
        messagebox.showwarning("Aviso", "Primero realice una busqueda")
        return

    ruta = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF", "*.pdf")], initialfile="resultado_busqueda.pdf")
    if ruta == "":
        return

    registros, buscado, coincidencias = ultimo
    estilos = getSampleStyleSheet()
    doc = SimpleDocTemplate(ruta, pagesize=A4)
    historia = []

    historia.append(Paragraph("Busqueda por Apellido Paterno", estilos["Title"]))
    historia.append(Paragraph("Fecha: " + datetime.now().strftime("%d/%m/%Y %H:%M"), estilos["Normal"]))
    historia.append(Spacer(1, 12))

    historia.append(Paragraph("Registros ingresados", estilos["Heading2"]))
    datos = [["Indice", "DNI", "Apellido paterno", "Apellido materno"]]
    for i in range(N):
        datos.append([str(i), registros[i][0], registros[i][1], registros[i][2]])
    tabla = Table(datos, repeatRows=1)
    tabla.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("ALIGN", (0, 0), (0, -1), "CENTER"),
    ]))
    historia.append(tabla)
    historia.append(Spacer(1, 16))

    historia.append(Paragraph("Resultado de la busqueda: " + buscado, estilos["Heading2"]))
    if len(coincidencias) == 0:
        historia.append(Paragraph("Apellido paterno no encontrado", estilos["Normal"]))
    else:
        datos = [["Indice", "Iteracion", "Contenido"]]
        for indice, iteracion, reg in coincidencias:
            datos.append([str(indice), str(iteracion), "DNI " + reg[0] + " | " + reg[1] + " " + reg[2]])
        tabla = Table(datos, repeatRows=1)
        tabla.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ]))
        historia.append(tabla)

    doc.build(historia)
    messagebox.showinfo("PDF", "Archivo guardado en:\n" + ruta)


ventana = tk.Tk()
ventana.title("Busqueda por Apellido Paterno")

tk.Label(ventana, text="Indice").grid(row=0, column=0, padx=5, pady=5)
tk.Label(ventana, text="DNI").grid(row=0, column=1, padx=5, pady=5)
tk.Label(ventana, text="Apellido paterno").grid(row=0, column=2, padx=5, pady=5)
tk.Label(ventana, text="Apellido materno").grid(row=0, column=3, padx=5, pady=5)

for i in range(N):
    tk.Label(ventana, text="[" + str(i) + "]").grid(row=i + 1, column=0, padx=5, pady=2)
    e_dni = tk.Entry(ventana, width=12)
    e_dni.grid(row=i + 1, column=1, padx=5, pady=2)
    e_pat = tk.Entry(ventana, width=20)
    e_pat.grid(row=i + 1, column=2, padx=5, pady=2)
    e_mat = tk.Entry(ventana, width=20)
    e_mat.grid(row=i + 1, column=3, padx=5, pady=2)
    filas.append((e_dni, e_pat, e_mat))

tk.Label(ventana, text="Apellido paterno a buscar:").grid(row=N + 1, column=0, columnspan=2, padx=5, pady=10)
entry_buscar = tk.Entry(ventana, width=20)
entry_buscar.grid(row=N + 1, column=2, padx=5, pady=10)
tk.Button(ventana, text="Buscar", command=buscar).grid(row=N + 1, column=3, padx=5, pady=10)

tk.Button(ventana, text="Guardar resultado en PDF", command=guardar_pdf).grid(row=N + 2, column=0, columnspan=4, pady=5)

lbl_resultado = tk.Label(ventana, text="", justify="left")
lbl_resultado.grid(row=N + 3, column=0, columnspan=4, padx=5, pady=5)

ventana.mainloop()