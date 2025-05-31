from tkinter import *

#configuracion de la ventana base
root = Tk()
root.title("Hola Mundo")
root.iconbitmap("icono.ico")
root.resizable(1, 1)  # Si se puede redimensionar

frame = Frame(root, width=480, height=320)
frame.pack(side="top", anchor="w")
frame.config(bg="lightgrey", cursor = "hand2")
frame.config(bd=20)  # Borde y relieve

label = Label(frame, text = "Hola Mundo")
root.mainloop()

