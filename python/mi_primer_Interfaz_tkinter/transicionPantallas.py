from tkinter import *

def mostrar_frame2():
    frame1.pack_forget()
    frame2.pack()

def volver_a_frame1():
    frame2.pack_forget()
    frame1.pack()

root = Tk()
root.title("Cambiar de pantalla con Tkinter")

# Frame 1: primera "pantalla"
frame1 = Frame(root)
Label(frame1, text="Esta es la pantalla 1").pack(pady=10)
Button(frame1, text="Ir a pantalla 2", command=mostrar_frame2).pack()
frame1.pack()

# Frame 2: segunda "pantalla"
frame2 = Frame(root)
Label(frame2, text="Esta es la pantalla 2").pack(pady=10)
Button(frame2, text="Volver a pantalla 1", command=volver_a_frame1).pack()

root.mainloop()
