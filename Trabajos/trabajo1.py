import tkinter as tk

ventana = tk.Tk()
ventana.geometry("400x300")

def saludo():
    nombre = cajatexto.get()  # obtenemos el texto de la caja
    print("Bienvenido " + nombre)
    etiqueta["text"] = "Bienvenido " + nombre

# Caja de texto
cajatexto = tk.Entry(ventana)
cajatexto.pack()

# Etiqueta
etiqueta = tk.Label(ventana, text="")
etiqueta.pack()

# Botón
boton1 = tk.Button(ventana, text="Presiona", command=saludo)
boton1.pack()

ventana.mainloop()