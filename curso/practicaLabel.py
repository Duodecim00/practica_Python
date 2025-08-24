from tkinter import *

root=Tk()

miFrame=Frame(root, width=500,height=400)

miFrame.pack()

miImagen=PhotoImage(file="curso/gozyuger.png")
label = Label(miFrame, image=miImagen)
label.place(x=100,y=200)
label.image = miImagen

#Label(miFrame, text="Hola alumnos de Pythom",fg="red",font=("Comic Sans MS",18)).place(x=100,y=200)

root.mainloop()