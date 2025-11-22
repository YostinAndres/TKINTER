import tkinter as tk

# --- Ventana ---
ventana = tk.Tk()
ventana.title("Contador Moderno")
ventana.geometry("420x350")
ventana.configure(bg="#1e1e1e")

# --- Estado del contador (sin variables globales) ---
class Contador:
    def __init__(self):
        self.valor = 0

contador = Contador()

# --- Estilos ---
estilo_boton = {"bg": "#3A7FDB", "fg": "white", "font": ("Segoe UI", 14, "bold"), "width": 12}
estilo_boton2 = {"bg": "#e74c3c", "fg": "white", "font": ("Segoe UI", 11, "bold"), "width": 12}

# --- Funciones ---
def aumentar():
    contador.valor += 1
    etiqueta.config(text=str(contador.valor))

def reiniciar():
    contador.valor = 0
    etiqueta.config(text=str(contador.valor))

# --- Card central ---
card = tk.Frame(ventana, bg="#2b2b2b", padx=25, pady=25)
card.place(relx=0.5, rely=0.5, anchor="center")

# --- Widgets ---
tk.Label(card, text="Contador de Clics", bg="#2b2b2b", fg="white",
         font=("Segoe UI", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

etiqueta = tk.Label(card, text="0", bg="#2b2b2b", fg="white", font=("Segoe UI", 55, "bold"))
etiqueta.grid(row=1, column=0, columnspan=2, pady=20)

btn_contar = tk.Button(card, text="Aumentar", command=aumentar, **estilo_boton)
btn_contar.grid(row=2, column=0, padx=10, pady=10)

btn_reiniciar = tk.Button(card, text="Reiniciar", command=reiniciar, **estilo_boton2)
btn_reiniciar.grid(row=2, column=1, padx=10, pady=10)

ventana.mainloop()