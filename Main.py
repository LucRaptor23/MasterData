import tkinter as tk
import tkinter.ttk as ttk
from crud import insertar, consultar, eliminar, actualizar
from estilos import aplicar_estilos   # Importamos la función de estilos

# Ventana principal
ventana = tk.Tk()
ventana.title("Menú CRUD MasterData")
ventana.geometry("400x400")

# --- Funciones CRUD ---
def ventana_registrar():
    win = tk.Toplevel(ventana)
    win.title("Registrar Dispositivo")
    win.geometry("400x400")

    entradas = {}
    for campo in ["Nombre","Marca","Tipo","IP","Estado","Precio","Stock"]:
        tk.Label(win, text=campo+":").pack()
        entrada = tk.Entry(win)
        entrada.pack()
        entradas[campo] = entrada

    def registrar():
        insertar(
            entradas["Nombre"].get(),
            entradas["Marca"].get(),
            entradas["Tipo"].get(),
            entradas["IP"].get(),
            entradas["Estado"].get(),
            entradas["Precio"].get(),
            entradas["Stock"].get()
        )
        tk.Label(win, text="Dispositivo registrado correctamente").pack(pady=10)

    tk.Button(win, text="Registrar", command=registrar).pack(pady=10)


def ventana_consultar():
    datos = consultar()
    win = tk.Toplevel(ventana)
    win.title("Dispositivos Registrados en MasterData")
    win.geometry("600x400")

    tabla = ttk.Treeview(win, columns=("ID","Nombre","Marca","Tipo","IP","Estado","Precio","Stock"), show="headings")
    tabla.pack(fill="both", expand=True)

    for col in ("ID","Nombre","Marca","Tipo","IP","Estado","Precio","Stock"):
        tabla.heading(col, text=col)
        tabla.column(col, width=80)

    for fila in datos:
        tabla.insert("", "end", values=fila)


def ventana_eliminar():
    win = tk.Toplevel(ventana)
    win.title("Eliminar Dispositivo")
    win.geometry("300x200")

    tk.Label(win, text="ID del Dispositivo a Eliminar:").pack()
    entrada_id = tk.Entry(win)
    entrada_id.pack()

    def eliminar_registro():
        eliminar(entrada_id.get())
        tk.Label(win, text=" Dispositivo eliminado").pack()

    tk.Button(win, text="Eliminar", command=eliminar_registro).pack(pady=10)


def ventana_actualizar():
    win = tk.Toplevel(ventana)
    win.title("Actualizar Dispositivo")
    win.geometry("400x400")

    entradas = {}
    for campo in ["ID","Nombre","Marca","Tipo","IP","Estado","Precio","Stock"]:
        label = tk.Label(win, text=campo+":")
        label.pack()
        entrada = tk.Entry(win)
        entrada.pack()
        entradas[campo] = entrada

    def actualizar_registro():
        actualizar(
            entradas["ID"].get(),
            entradas["Nombre"].get(),
            entradas["Marca"].get(),
            entradas["Tipo"].get(),
            entradas["IP"].get(),
            entradas["Estado"].get(),
            entradas["Precio"].get(),
            entradas["Stock"].get()
        )
        tk.Label(win, text=" Dispositivo actualizado correctamente").pack(pady=10)

    tk.Button(win, text="Actualizar", command=actualizar_registro).pack(pady=10)


# --- Aplicar estilos y conectar botones ---
aplicar_estilos(
    ventana,
    ventana_registrar,
    ventana_consultar,
    ventana_eliminar,
    ventana_actualizar
)

# Mantener ventana abierta
ventana.mainloop()
