import tkinter as tk

def agregar(valor):
    entrada.insert(tk.END, valor)

def limpiar():
    entrada.delete(0, tk.END)

def calcular():
    try:
        resultado = eval(entrada.get())
        entrada.delete(0, tk.END)
        entrada.insert(tk.END, resultado)
    except:
        entrada.delete(0, tk.END)
        entrada.insert(tk.END, "Error")

ventana = tk.Tk()
ventana.title("Mi Calculadora")
ventana.geometry("320x420")
ventana.configure(bg="#1e1e1e")  # Fondo oscuro

# Entrada
entrada = tk.Entry(ventana, font=("Calibri", 22), bd=5, relief="ridge", justify="right")
entrada.pack(fill="x", padx=10, pady=15)

# Frame de botones
frame = tk.Frame(ventana, bg="#1e1e1e")
frame.pack()

# Estilo general
estilo = {
    "font": ("Arial", 16, "bold"),
    "width": 5,
    "height": 2,
    "bg": "#3a3a3a",
    "fg": "white",
    "activebackground": "#505050"
}

# Botones en orden
botones = [
    ("7",0,0), ("8",0,1), ("9",0,2), ("/",0,3),
    ("4",1,0), ("5",1,1), ("6",1,2), ("*",1,3),
    ("1",2,0), ("2",2,1), ("3",2,2), ("-",2,3),
    ("0",3,0), (".",3,1), ("=",3,2), ("+",3,3),
]

# Crear los botones
for texto, fila, columna in botones:
    if texto == "=":
        cmd = calcular
        color = "#007acc"
    else:
        cmd = lambda t=texto: agregar(t)
        color = "#3a3a3a"

    tk.Button(frame, text=texto, command=cmd, bg=color, fg="white",
              width=5, height=2, font=("Arial",16,"bold")).grid(row=fila, column=columna, padx=5, pady=5)

# Botón limpiar
tk.Button(ventana, text="Borrar", command=limpiar,
          font=("Arial",16,"bold"), bg="#cc3300",
          fg="white", width=10, height=1).pack(pady=10)

ventana.mainloop()