from tkinter import *

raiz = Tk()

miFrame =Frame(raiz, width=1200, height=600)
miFrame.pack()

minombre = StringVar()

cuadroNombre = Entry(miFrame,textvariable=minombre)
cuadroNombre.grid(row=0, column=1, padx=5, pady=5)
cuadroNombre.config(fg="red", justify="center")

cuadroPass = Entry(miFrame)
cuadroPass.grid(row=1, column=1 , padx=5, pady=5)
cuadroPass.config(show="*")

cuadroApellido = Entry(miFrame)
cuadroApellido.grid(row=2, column=1 , padx=5, pady=5)

cuadroDireccion = Entry(miFrame)
cuadroDireccion.grid(row=3, column=1 , padx=5, pady=5)

textoComentarios=Text(miFrame, width=16, height=5)
textoComentarios.grid(row=4, column=1, padx=10, pady=10)

ScrollVert=Scrollbar(miFrame,command=textoComentarios.yview)
ScrollVert.grid(row=4, column=2, sticky="nsew")

textoComentarios.config(yscrollcommand=ScrollVert.set)

nombreLabel=Label(miFrame,text="nombre: ")
nombreLabel.grid(row=0, column=0, sticky="e", padx=5, pady=5)

apellidoLabel=Label(miFrame,text="Apellido: ")
apellidoLabel.grid(row=2, column=0, sticky="e", padx=5, pady=5)

direccionLabel=Label(miFrame,text="direccion de casa: ")
direccionLabel.grid(row=3, column=0, sticky="e", padx=5, pady=5)

passLabel=Label(miFrame,text="contraseña: ")
passLabel.grid(row=1, column=0, sticky="e", padx=5, pady=5)

comentariosLabel=Label(miFrame,text="Comentarios: ")
comentariosLabel.grid(row=4, column=0, sticky="e", padx=5, pady=5)

def codigoBoton():
    minombre.set("juan")

botonEnviar= Button(raiz, text="Enviar", command=codigoBoton)
botonEnviar.pack()

raiz.mainloop()