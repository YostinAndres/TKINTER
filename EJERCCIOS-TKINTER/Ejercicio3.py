import tkinter as tk

# --- Ventana principal ---
ventana = tk.Tk()
ventana.title("Lista de Tareas Pro")
ventana.geometry("450x450")
ventana.configure(bg="#1e1e1e")

# --- Estilos ---
estilo_label = {"bg": "#2b2b2b", "fg": "white", "font": ("Segoe UI", 11)}
estilo_boton = {"bg": "#3A7FDB", "fg": "white", "font": ("Segoe UI", 11, "bold"), "width": 12}
estilo_entry = {"font": ("Segoe UI", 12), "width": 25}

# --- Funciones ---
def agregar_tarea():
    tarea = entrada_tarea.get().strip()
    if tarea:
        lista.insert(tk.END, tarea)
        entrada_tarea.delete(0, tk.END)
    else:
        estado.config(text="⚠ Escribe una tarea primero", fg="red")

def eliminar_tarea():
    seleccion = lista.curselection()
    if seleccion:
        lista.delete(seleccion)
        estado.config(text=" Tarea eliminada", fg="#00ff88")
    else:
        estado.config(text=" Selecciona una tarea", fg="red")

# --- Card central ---
card = tk.Frame(ventana, bg="#2b2b2b", padx=20, pady=20)
card.place(relx=0.5, rely=0.5, anchor="center")

# --- Título ---
tk.Label(card, text="Lista de Tareas", bg="#2b2b2b", fg="white",
         font=("Segoe UI", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

# --- Entrada ---
tk.Label(card, text="Nueva tarea:", **estilo_label).grid(row=1, column=0, sticky="w")
entrada_tarea = tk.Entry(card, **estilo_entry)
entrada_tarea.grid(row=2, column=0, columnspan=2, pady=(5, 10))

# --- Botones ---
btn_agregar = tk.Button(card, text="Agregar", command=agregar_tarea, **estilo_boton)
btn_agregar.grid(row=3, column=0, pady=5, padx=5)

btn_eliminar = tk.Button(card, text="Eliminar", command=eliminar_tarea, **estilo_boton)
btn_eliminar.grid(row=3, column=1, pady=5, padx=5)

# --- Lista ---
lista = tk.Listbox(card, width=35, height=10, font=("Segoe UI", 11),
                   bg="#1e1e1e", fg="white", selectbackground="#3A7FDB")
lista.grid(row=4, column=0, columnspan=2, pady=10)

# --- Estado ---
estado = tk.Label(card, text="", bg="#2b2b2b", fg="white", font=("Segoe UI", 10))
estado.grid(row=5, column=0, columnspan=2)

ventana.mainloop()