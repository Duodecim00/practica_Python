from tkinter import *

raiz=Tk()

raiz.title("Ventana de preubas")
#raiz.resizable(0,0)
raiz.iconbitmap("graficos/funatics.ico")

raiz.geometry("650x350")

raiz.config(bg="green")

miFrame=Frame()
miFrame.pack()
miFrame.config(bg="red")
miFrame.config(width="650",height="350")
miFrame.config(bd=35)
miFrame.config(relief="sunken")
miFrame.config(cursor="pirate")

raiz.mainloop()