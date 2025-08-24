from tkinter import *

root= Tk()

root.title("Ejemplo")

playa=IntVar()
montana=IntVar()
turismoRural=IntVar()

def opcionesViaje():

    opcionEscogida=""

    if(playa.get()==1):
        opcionEscogida+="playa"
    
    if(montana.get()==1):
        opcionEscogida+="montaña"
    
    if(turismoRural.get()==1):
        opcionEscogida+="turismoRural"
    
    textoFinal.config(text=opcionEscogida)

foto= PhotoImage(file="curso/patojazz.png")
foto = foto.subsample(5, 5)
Label(root, image=foto).pack()

frame= Frame(root)
frame.pack()

Label(frame, text="elige destinos", width=50).pack()

Checkbutton(frame, text="Playa", variable=playa, onvalue=1, offvalue=0, command=opcionesViaje).pack()
Checkbutton(frame, text="Monstaña", variable=montana, onvalue=1, offvalue=0, command=opcionesViaje).pack()
Checkbutton(frame, text="Turista rural", variable=turismoRural, onvalue=1, offvalue=0, command=opcionesViaje).pack()


textoFinal=Label(frame)
textoFinal.pack()

root.mainloop()