from tkinter import *
from PIL import Image, ImageTk

# Función para redimensionar la imagen manteniendo la proporción
def redimensionar_imagen(ruta, ancho_max, alto_max):
    imagen = Image.open(ruta)
    imagen.thumbnail((ancho_max, alto_max), Image.LANCZOS)  # LANCZOS para mejor calidad
    return ImageTk.PhotoImage(imagen)

def seleccionar():
    cadena = ""
    if leche.get():
        cadena += "Con leche"
    else:
        cadena += "Sin leche"
    if azucar.get():
        cadena += " y con azúcar"
    else:
        cadena += " y sin azúcar"
    
    monitor.config(text=cadena)

# Configuración de la ventana principal
root = Tk()
root.title("Cafetería")
root.config(bd=15)

leche = IntVar()
azucar = IntVar()

# Cargar y redimensionar imagen desde PIL
imagen_tk = redimensionar_imagen("cafe.gif", 100, 100)

# Mostrar imagen
Label(root, image=imagen_tk).pack(side="left")

# Controles
frame = Frame(root)
frame.pack(side="left")

Label(frame, text="¿Cómo quieres el café?", font=("Raleway", 12)).pack(anchor="w")
Checkbutton(frame, text="Con leche", font=("Raleway", 11), variable=leche, onvalue=1, command=seleccionar).pack(anchor="w")
Checkbutton(frame, text="Con azúcar", font=("Raleway", 11), variable=azucar, onvalue=1, command=seleccionar).pack(anchor="w")

monitor = Label(frame)
monitor.pack()

# Ejecutar ventana
root.mainloop()
