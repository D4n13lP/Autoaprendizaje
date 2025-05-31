from tkinter import *

# def hola():
#     print("Hola, mundo!")

# def crear_label():
#     label = Label(root, text="Label creada dinamicamente", font=("Arial", 16))
#     label.pack()

# Configuración de la ventana principal

def Sumar():
    r.set( float(n1.get()) + float(n2.get()) )
    borrar()

def Restar():
    r.set( float(n1.get()) - float(n2.get()) )
    borrar()

def Producto():
    r.set( float(n1.get()) * float(n2.get()) )
    borrar()

def borrar():
    n1.set("")
    n2.set("")

root = Tk()
root.config(bd=15, bg="lightblue")
root.title("Sumador")


n1 = StringVar()
n2 = StringVar()
r = StringVar()

Label(root, text="Número 1:", bg="lightblue").pack()
Entry(root, justify="center", textvariable=n1).pack()
Label(root, text="Número 2:", bg="lightblue").pack()
Entry(root, justify="center", textvariable=n2).pack()
frameBotones = Frame(root)
frameBotones.pack(pady=10)
Button( frameBotones, text="Sumar", command=lambda: ( Sumar() ) ).grid(row = 0, column = 0) 
Button( frameBotones, text="Restar", command=lambda: ( Restar() ) ).grid(row = 0, column = 1)   
Button( frameBotones, text="Producto", command=lambda: ( Producto() ) ).grid(row = 0, column = 2)   
Label(root, text="Resultado:", bg="lightblue").pack()
Entry(root, justify="center", textvariable=r, state="disabled").pack()

# Button(root, text="Click Me", command=lambda: (hola(), crear_label())).pack()


root.mainloop()