from tkinter import *

# Configuracion de la raíz
root = Tk()

label1 = Label(root, text="Nombre:")
label1.grid(row=0, column=0, sticky="e", padx=5, pady=5)

entry = Entry(root)
entry.grid(row=0, column=1, padx=5, pady=5)
entry.config(justify="right", state="normal")  # Justifica a la derecha y deshabilita la entrada
entry.insert(1, "Daniel")  # Inserta un texto por defecto


label2 = Label(root, text="Contraseña:")
label2.grid(row=1, column=0, sticky="e", padx=5, pady=5)

entry2 = Entry(root)
entry2.grid(row=1, column=1, padx=5, pady=5)
entry2.config(justify="center", show="*")  # Justifica al centro y oculta el texto

  

# Bucle de la aplicacion para que no se cierre
root.mainloop()