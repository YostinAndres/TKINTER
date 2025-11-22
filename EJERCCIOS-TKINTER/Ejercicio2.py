import tkinter as tk

# --- Ventana principal ---
ventana = tk.Tk()
ventana.title("Conversor Pro")
ventana.geometry("420x330")
ventana.configure(bg="#1e1e1e")

# --- Estilos ---
estilo_label = {"bg": "#1e1e1e", "fg": "white", "font": ("Segoe UI", 11)}
estilo_boton = {"bg": "#3A7FDB", "fg": "white", "font": ("Segoe UI", 11, "bold"), "width": 12, "pady": 5}
estilo_entry = {"font": ("Segoe UI", 12), "width": 20}

# --- Funciones ---
def c_a_f():
    try:
        c = float(entry_temp.get())
        f = (c * 9/5) + 32
        resultado.config(text=f"{c} °C = {f:.2f} °F", fg="#00ff88")
    except ValueError:
        resultado.config(text=" Ingresa un número válido", fg="red")

def f_a_c():
    try:
        f = float(entry_temp.get())
        c = (f - 32) * 5/9
        resultado.config(text=f"{f} °F = {c:.2f} °C", fg="#00ff88")
    except ValueError:
        resultado.config(text=" Ingresa un número válido", fg="red")

# --- Tarjeta central ---
card = tk.Frame(ventana, bg="#2b2b2b", padx=20, pady=20)
card.place(relx=0.5, rely=0.5, anchor="center")

# --- Widgets ---
tk.Label(card, text="Conversor de Temperatura", bg="#2b2b2b",
         fg="white", font=("Segoe UI", 15, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(card, text="Valor:", bg="#2b2b2b", fg="white",
         font=("Segoe UI", 11)).grid(row=1, column=0, sticky="w")

entry_temp = tk.Entry(card, **estilo_entry)
entry_temp.grid(row=2, column=0, columnspan=2, pady=5)

# Botones
btn_c_f = tk.Button(card, text="°C  →  °F", command=c_a_f, **estilo_boton)
btn_c_f.grid(row=3, column=0, pady=10, padx=5)

btn_f_c = tk.Button(card, text="°F  →  °C", command=f_a_c, **estilo_boton)
btn_f_c.grid(row=3, column=1, pady=10, padx=5)

# Resultado
resultado = tk.Label(card, text="", bg="#2b2b2b", fg="white", font=("Segoe UI", 12, "bold"))
resultado.grid(row=4, column=0, columnspan=2, pady=10)

# Info
tk.Label(card, text="Ingresa un valor y selecciona la conversión.",
         bg="#2b2b2b", fg="gray", font=("Segoe UI", 9)).grid(row=5, column=0, columnspan=2)

ventana.mainloop()