import tkinter as tk
from tkinter import font

# Función para calcular la edad
def calcular_edad():
    try:
        anio_nacimiento = int(entry_anio.get())   
        anio_actual = 2025                       
        edad = anio_actual - anio_nacimiento   
        label_resultado.config(
            text=f"Tienes aproximadamente {edad} años.", fg="green"
        )
    except ValueError:
        label_resultado.config(
            text="Por favor ingresa un año válido.", fg="red"
        )

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Calculadora de Edad")  
ventana.configure(bg="white")         

ancho_ventana = 350
alto_ventana = 200

ancho_pantalla = ventana.winfo_screenwidth()
alto_pantalla = ventana.winfo_screenheight()

x = (ancho_pantalla // 2) - (ancho_ventana // 2)
y = (alto_pantalla // 2) - (alto_ventana // 2)

ventana.geometry(f"{ancho_ventana}x{alto_ventana}+{x}+{y}")

fuente_titulo = font.Font(family="Arial", size=14, weight="bold")
fuente_normal = font.Font(family="Arial", size=11)

# Etiqueta título
label_titulo = tk.Label(
    ventana, text="CALCULADORA DE EDAD", bg="white", fg="brown", font=fuente_titulo
)
label_titulo.grid(row=0, column=0, columnspan=2, pady=10)

# Etiqueta Año de nacimiento
label_anio = tk.Label(ventana, text="Año de nacimiento:", bg="white", font=fuente_normal)
label_anio.grid(row=1, column=0, padx=10, pady=10)

# Caja de texto para ingresar el año
entry_anio = tk.Entry(ventana, font=fuente_normal, justify="center")
entry_anio.grid(row=1, column=1, padx=10, pady=10)

# Botón para calcular edad
boton_calcular = tk.Button(
    ventana,
    text="Calcular Edad",
    command=calcular_edad,
    bg="brown",
    fg="white",
    font=fuente_normal,
    relief="ridge",
    padx=10,
    pady=5,
)
boton_calcular.grid(row=2, column=0, columnspan=2, pady=10)

label_resultado = tk.Label(ventana, text="", bg="white", font=fuente_normal)
label_resultado.grid(row=3, column=0, columnspan=2, pady=10)

ventana.mainloop()