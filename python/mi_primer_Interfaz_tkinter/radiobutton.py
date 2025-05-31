from tkinter import *

def seleccionar():
    monitor.config(text="{}".format(opcion.get()))

def reset():
    opcion.set(None)
    monitor.config(text="")

root = Tk()

opcion = IntVar() 

Radiobutton(root, text="Option 1", variable=opcion, value=1, command=seleccionar).pack()
Radiobutton(root, text="Option 2", variable=opcion, value=2, command=seleccionar).pack()
Radiobutton(root, text="Option 3", variable=opcion, value=3, command=seleccionar).pack()

Button(root, text="Reset", command=reset).pack()

monitor = Label(root)
monitor.pack()


root.mainloop()