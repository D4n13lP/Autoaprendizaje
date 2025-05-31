from tkinter import *

root = Tk()
root.resizable(1, 1)

# frame = Frame(root, width=480, height=320)
# frame.pack()
frame = Frame(root, width=320, height=480)
frame.pack(side ="top", anchor="w")
frame.config(padx=15, pady=10)

# label  = Label(frame, text="Hola Mundo", bg="lightgrey", fg="blue", font=("Arial", 20), bd=10, relief="groove")
# label.place(x=50, y=50)
# label = Label(root, text="Hola Mundo", bg="lightgrey", fg="blue", font=("Arial", 20), bd=10, relief="groove").pack(anchor="nw")
# label = Label(root, text="Otra Etiqueta", bg="lightgrey", fg="blue", font=("Arial", 20), bd=10, relief="groove").pack(anchor="center")
# label = Label(root, text="Ultima Etiqueta", bg="lightgrey", fg="blue", font=("Arial", 20), bd=10, relief="groove").pack(anchor="se")

# label = Label(root, text="Hola Mundo").pack(anchor="w")
# label = Label(root, text="Otra Etiqueta").pack(anchor="w")
# label = Label(root, text="Ultima Etiqueta").pack(anchor="w")

label = Label(frame, text="Hola Mundo").pack(anchor="w")
label = Label(frame, text="Otra Etiqueta").pack(anchor="w")
label = Label(frame, text="Ultima Etiqueta").pack(anchor="w")

# imagen = PhotoImage(file="homero.gif")
#Label(root, image=imagen, bd=0).pack(side="left")

root.mainloop()  