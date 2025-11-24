import random
import tkinter as tk
from tkinter import messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# -------------------------
# Funciones
# -------------------------

def generar_lista(n):
    lista = []
    for _ in range(n):
        lista.append(random.random())
    return lista

def calcular_media(lista):
    total = 0
    for x in lista:
        total += x
    return total / len(lista)

def calcular_varianza(lista, media):
    suma = 0
    for x in lista:
        suma += (x - media) ** 2
    return suma / len(lista)

def ejecutar():
    try:
        n = int(entrada_num.get())
        if n < 1000:
            messagebox.showerror("Error", "Debes generar al menos 1000 números.")
            return
    except:
        messagebox.showerror("Error", "Introduce un número válido.")
        return

    lista = generar_lista(n)
    m = calcular_media(lista)
    v = calcular_varianza(lista, m)
    d = v ** 0.5  # desviación estándar

    # Mostrar resultados en etiquetas
    etiqueta_media.config(text=f"Media: {m:.3f}")
    etiqueta_varianza.config(text=f"Varianza: {v:.3f}")
    etiqueta_desv.config(text=f"Desviación estándar: {d:.3f}")

    # Crear gráfico
    fig = Figure(figsize=(6, 4), dpi=100, facecolor='white')
    plot = fig.add_subplot(111)
    
    # Línea de los números (azul)
    plot.plot(lista, color='blue', label='Números')
    
    # Línea de la media (rojo punteado)
    plot.axhline(m, color='red', linestyle='--', label='Media')
    
    # Banda de desviación estándar (azul claro semitransparente)
    y_sup = [m + d]*len(lista)
    y_inf = [m - d]*len(lista)
    plot.fill_between(range(len(lista)), y_inf, y_sup, color='lightblue', alpha=0.4, label='Desviación estándar')
    
    plot.set_title("Números generados con estadísticas")
    plot.set_xlabel("Índice")
    plot.set_ylabel("Valor")
    plot.set_ylim(0, 1)
    plot.legend()

    # Mostrar en Tkinter
    canvas = FigureCanvasTkAgg(fig, master=ventana)
    canvas.draw()
    canvas.get_tk_widget().grid(row=6, column=0, columnspan=2, pady=10)

# -------------------------
# Interfaz Tkinter
# -------------------------

ventana = tk.Tk()
ventana.title("Ejercicio 2 - Colores normales")
ventana.config(bg="white")

tk.Label(ventana, text="Introduce cuántos números generar (mínimo 1000):", 
         bg="white", fg="black", font=("Arial", 12)).grid(row=0, column=0)
entrada_num = tk.Entry(ventana, bg="lightgray", fg="black", font=("Arial", 12))
entrada_num.grid(row=0, column=1)

boton = tk.Button(ventana, text="Generar y mostrar", command=ejecutar, 
                  bg="blue", fg="white", font=("Arial", 12))
boton.grid(row=1, column=0, columnspan=2, pady=5)

etiqueta_media = tk.Label(ventana, text="Media: ", bg="white", fg="black", font=("Arial", 12))
etiqueta_media.grid(row=2, column=0, columnspan=2)
etiqueta_varianza = tk.Label(ventana, text="Varianza: ", bg="white", fg="black", font=("Arial", 12))
etiqueta_varianza.grid(row=3, column=0, columnspan=2)
etiqueta_desv = tk.Label(ventana, text="Desviación estándar: ", bg="white", fg="black", font=("Arial", 12))
etiqueta_desv.grid(row=4, column=0, columnspan=2)

ventana.mainloop()
