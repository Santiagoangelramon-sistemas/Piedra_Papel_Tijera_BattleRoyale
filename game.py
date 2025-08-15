# Se importan las librerias necesarias
from tkinter import *
from tkinter import messagebox
import random

# -----------------------------
# Funciones del juego
# -----------------------------

def jugar(eleccion_jugador):
    """
    Función principal del juego.
    Determina la elección del computador, compara los resultados y actualiza la interfaz.
    """
    opciones = ["Piedra", "Papel", "Tijera"]
    eleccion_computador = random.choice(opciones)
    
    # Actualizar las etiquetas con las elecciones
    eleccion_jugador_label.config(text=f"Tu elección: {eleccion_jugador}")
    eleccion_computador_label.config(text=f"Elección del PC: {eleccion_computador}")

    # Lógica del juego
    if eleccion_jugador == eleccion_computador:
        resultado = "¡Es un empate!"
    elif (eleccion_jugador == "Piedra" and eleccion_computador == "Tijera") or \
         (eleccion_jugador == "Papel" and eleccion_computador == "Piedra") or \
         (eleccion_jugador == "Tijera" and eleccion_computador == "Papel"):
        resultado = "¡Ganaste! :D"
        puntos_jugador.set(puntos_jugador.get() + 1)
    else:
        
        resultado = "¡Perdiste! :("
        puntos_computador.set(puntos_computador.get() + 1)

    
    t_resultados.delete("1.0", END)
    t_resultados.insert(END, resultado)

def reset_juego():
    """
    Reinicia el marcador del juego y limpia la interfaz de elecciones.
    """
    puntos_jugador.set(0)
    puntos_computador.set(0)
    eleccion_jugador_label.config(text="Tu elección: ")
    eleccion_computador_label.config(text="Elección del PC: ")
    t_resultados.delete("1.0", END)
    t_resultados.insert(END, "Juego reiniciado. ¡Haz tu primera jugada!")

def salir():
    """
    Muestra una confirmación antes de cerrar la aplicación.
    """
    respuesta = messagebox.askokcancel("Confirmación", "¿Quieres salir del juego?")
    if respuesta:
        ventana_principal.destroy()

# -----------------------------
# Ventana principal de la app
# -----------------------------

ventana_principal = Tk()
ventana_principal.title("Piedra, Papel o Tijera")
ventana_principal.geometry("600x500")
ventana_principal.resizable(0, 0)
ventana_principal.config(bg="#1c1c1c") # Fondo gris oscuro

# --------------------------
# Variables globales
# --------------------------
puntos_jugador = IntVar(value=0)
puntos_computador = IntVar(value=0)

# -------------------------
# Frame principal
# -------------------------
frame_juego = Frame(ventana_principal)
frame_juego.config(bg="#2d2d2d", width=580, height=480, bd=5, relief="solid")
frame_juego.place(x=10, y=10)

# Título y subtítulos
titulo = Label(frame_juego, text="¡Piedra, Papel o Tijera!", fg="white", bg="#2d2d2d", font=("Arial", 20, "bold"))
titulo.place(x=150, y=20)

subtitulo_puntos = Label(frame_juego, text="Marcador", fg="white", bg="#2d2d2d", font=("Arial", 16))
subtitulo_puntos.place(x=240, y=70)

# Marcadores
label_puntos_jugador = Label(frame_juego, text="Tú:", fg="white", bg="#2d2d2d", font=("Arial", 14))
label_puntos_jugador.place(x=180, y=100)
display_puntos_jugador = Label(frame_juego, textvariable=puntos_jugador, fg="#00ff00", bg="#2d2d2d", font=("Arial", 14))
display_puntos_jugador.place(x=220, y=100)

label_puntos_computador = Label(frame_juego, text="PC:", fg="white", bg="#2d2d2d", font=("Arial", 14))
label_puntos_computador.place(x=340, y=100)
display_puntos_computador = Label(frame_juego, textvariable=puntos_computador, fg="#ff0000", bg="#2d2d2d", font=("Arial", 14))
display_puntos_computador.place(x=380, y=100)

# Etiquetas de elección
eleccion_jugador_label = Label(frame_juego, text="Tu elección:", fg="white", bg="#2d2d2d", font=("Arial", 14))
eleccion_jugador_label.place(x=100, y=160)

eleccion_computador_label = Label(frame_juego, text="Elección del PC:", fg="white", bg="#2d2d2d", font=("Arial", 14))
eleccion_computador_label.place(x=300, y=160)

# -----------------------------
# Frame de botones de juego
# -----------------------------
frame_botones = Frame(frame_juego)
frame_botones.config(bg="#2d2d2d", width=500, height=150)
frame_botones.place(x=40, y=200)

# Cargar las imágenes
# NOTA: Asegúrate de tener estas imágenes en una carpeta "img" dentro del mismo directorio.
# Opcionalmente, puedes usar Emojis o texto en lugar de imágenes si no las tienes.
try:
    img_piedra = PhotoImage(file="Roca1.png")
    img_papel = PhotoImage(file="papel2.png")
    img_tijera = PhotoImage(file="Tijera3.png")
except TclError:
    # Manejo de error si las imágenes no se encuentran
    print("No se encontraron las imágenes. Usando texto en los botones.")
    img_piedra = None
    img_papel = None
    img_tijera = None

# Botones del juego con imágenes o texto
bt_piedra = Button(frame_botones, image=img_piedra, text="Piedra", compound="top", command=lambda: jugar("Piedra"))
bt_piedra.config(bg="#3b82f6", relief="raised")
bt_piedra.place(x=0, y=0, width=150, height=100)

bt_papel = Button(frame_botones, image=img_papel, text="Papel", compound="top", command=lambda: jugar("Papel"))
bt_papel.config(bg="#f59e0b", relief="raised")
bt_papel.place(x=175, y=0, width=150, height=100)

bt_tijera = Button(frame_botones, image=img_tijera, text="Tijera", compound="top", command=lambda: jugar("Tijera"))
bt_tijera.config(bg="#ef4444", relief="raised")
bt_tijera.place(x=350, y=0, width=150, height=100)

# -----------------------------
# Frame de resultados
# -----------------------------
frame_resultados = Frame(frame_juego)
frame_resultados.config(bg="#2d2d2d", width=500, height=80)
frame_resultados.place(x=40, y=320)

t_resultados = Text(frame_resultados, width=45, height=2, bd=2)
t_resultados.config(bg="#3a3a3a", fg="white", font=("Arial", 14), relief="flat")
t_resultados.insert(END, "¡Elige tu jugada para empezar!")
t_resultados.place(x=0, y=0)

# -----------------------------
# Frame de control
# -----------------------------
frame_control = Frame(frame_juego)
frame_control.config(bg="#2d2d2d", width=500, height=50)
frame_control.place(x=40, y=410)

# Botones de control
bt_reset = Button(frame_control, text="Reiniciar", command=reset_juego)
bt_reset.config(font=("Arial", 12), bg="#4b5563", fg="white", relief="raised")
bt_reset.place(x=100, y=0, width=120, height=40)

bt_salir = Button(frame_control, text="Salir", command=salir)
bt_salir.config(font=("Arial", 12), bg="#ff0000", fg="white", relief="raised")
bt_salir.place(x=280, y=0, width=120, height=40)


# ----------------------------
# Iniciar la app
# -----------------------------
ventana_principal.mainloop()
