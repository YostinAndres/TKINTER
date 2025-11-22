import tkinter as tk

ventana = tk.Tk()
ventana.title("Botones Acomodados")
ventana.geometry("400x300")
ventana.configure(bg="#e8e8e8")

# Botones con estilo diferente
boton1 = tk.Button(ventana, text="Uno", width=12, height=3, bg="#4CAF50", fg="white")
boton2 = tk.Button(ventana, text="Dos", width=12, height=3, bg="#2196F3", fg="white")
boton3 = tk.Button(ventana, text="Tres", width=12, height=3, bg="#FF5722", fg="white")

# Nuevo acomodo (cuadrado)
boton1.grid(row=0, column=0, padx=10, pady=10)
boton2.grid(row=0, column=1, padx=10, pady=10)
boton3.grid(row=1, column=0, padx=10, pady=10)

ventana.mainloop()