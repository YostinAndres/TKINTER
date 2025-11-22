import tkinter as tk

# Ventana principal
ventana = tk.Tk()
ventana.title("Registro de Usuario")
ventana.geometry("420x300")
ventana.configure(bg="#1e1e1e")  # Fondo oscuro

# ----- Estilo -----
estilo_label = {"bg": "#1e1e1e", "fg": "white", "font": ("Segoe UI", 11)}
estilo_entry = {"width": 30, "font": ("Segoe UI", 10)}
estilo_boton = {"bg": "#0078D4", "fg": "white",
                "font": ("Segoe UI", 11, "bold"), "width": 15}

# ----- Función -----
def registrar():
    nombre = entrada_nombre.get()
    edad = entrada_edad.get()
    correo = entrada_email.get()

    if not edad.isdigit():
        resultado.config(text=" La edad debe ser numérica.", fg="red")
        return

    resultado.config(
        text=f"✔ Registro Guardado\nNombre: {nombre}\nEdad: {edad}\nCorreo: {correo}",
        fg="#2ecc71"
    )

# ----- Contenedor tipo tarjeta -----
card = tk.Frame(ventana, bg="#2c2c2c", padx=20, pady=20)
card.place(relx=0.5, rely=0.5, anchor="center")

# ----- Campos -----
tk.Label(card, text="Nombre completo:", **estilo_label).grid(row=0, column=0, sticky="w")
entrada_nombre = tk.Entry(card, **estilo_entry)
entrada_nombre.grid(row=1, column=0, pady=(0, 10))

tk.Label(card, text="Edad:", **estilo_label).grid(row=2, column=0, sticky="w")
entrada_edad = tk.Entry(card, **estilo_entry)
entrada_edad.grid(row=3, column=0, pady=(0, 10))

tk.Label(card, text="Email:", **estilo_label).grid(row=4, column=0, sticky="w")
entrada_email = tk.Entry(card, **estilo_entry)
entrada_email.grid(row=5, column=0, pady=(0, 10))

tk.Button(card, text="Guardar Registro", command=registrar, **estilo_boton).grid(row=6, column=0, pady=10)

resultado = tk.Label(card, text="", bg="#2c2c2c", fg="white", font=("Segoe UI", 10))
resultado.grid(row=7, column=0, pady=5)

ventana.mainloop()