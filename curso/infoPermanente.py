import pickle

class Persona:

    def __init__(self, nombre, genero, edad):
        self.nombre=nombre
        self.genero=genero
        self.edad=edad
        print("Se ha creado una persona nueva con el nombre de ", self.nombre)

    def __str__(self):
        #return "{} {} {}".format(self.nombre, self.genero, self.edad)
        return f"{self.nombre} {self.genero} {self.edad}"

class ListaPersonas:
    personas=[]

    def __init__(self):
        
        ListaDePersonas=open("ficheroExterno","ab+")
        ListaDePersonas.seek(0)

        try:
            self.personas=pickle.load(ListaDePersonas)
            print("se cargaron {} perdonas del fichero externo".format(len(self.personas)))
        
        except:
            print("el fichero esta vacio")
        
        finally:
            ListaDePersonas.close()
            del(ListaDePersonas)

    def agregarPersonas(self,p):
        self.personas.append(p)
        self.guardarPersonasEnficheroExterno()

    def mostrarPersonas(self):
        for p in self.personas:
            print(p)

    def guardarPersonasEnficheroExterno(self):
        ListaDePersonas=open("ficheroExterno","wb")
        pickle.dump(self.personas,ListaDePersonas)
        ListaDePersonas.close()
        del(ListaDePersonas)

    def mostrarInfoficheroExterno(self):
        print(" la informacion del fichero externo es la siguiente: ")
        for p in self.personas:
            print (p)

miLista=ListaPersonas()
persona=Persona("ana","femenino",19)
miLista.agregarPersonas(persona)
miLista.mostrarInfoficheroExterno()




#p=Persona("sandra","femenino",29)
#miLista.agregarPersonas(p)

#p=Persona("Antonio","masculino",29)
#miLista.agregarPersonas(p)

#p=Persona("ana","femenino",29)
#miLista.agregarPersonas(p)

#miLista.mostrarPersonas()