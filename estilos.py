import tkinter as tk

def aplicar_estilos(ventana, registrar_cmd, consultar_cmd, eliminar_cmd, actualizar_cmd):
    # Fondo
    ventana.configure(bg="#2c3e50")

    # Título
    titulo = tk.Label(
        ventana,
        text="Menú CRUD MasterData",
        font=("Arial", 18, "bold"),
        fg="white",
        bg="#2c3e50"
    )
    titulo.pack(pady=20)

    # Botones principales conectados a tus funciones
    botones = [
        ("Registrar Dispositivo", "#27ae60", registrar_cmd),
        ("Consultar Dispositivos", "#2980b9", consultar_cmd),
        ("Eliminar Dispositivo", "#c0392b", eliminar_cmd),
        ("Actualizar Dispositivo", "#f39c12", actualizar_cmd)
    ]

    for texto, color, comando in botones:
        tk.Button(
            ventana,
            text=texto,
            font=("Arial", 12, "bold"),
            bg=color,
            fg="white",
            width=25,
            height=2,
            command=comando
        ).pack(pady=8)
