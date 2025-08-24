class Coche():

    def __init__(self):
        self.__largoChasis=250
        self.__anchoChasis=120
        self.__ruedas=4
        self.__enmarcha=False

    def arrancar(self,arrancamos):
        self.__enmarcha=arrancamos

        if(self.__enmarcha):
            chequeo=self.__chequeo_interno()

        if(self.__enmarcha and chequeo):
            return "el corre esta en marcha"
        elif(self.__enmarcha and chequeo==False):
            return "algo ha ido mal en el chequeo. no podemos arrancar"      
        else:
            return "el coche esta parado"
        
    def estado(self):
        print("el coche tiene ", self.__ruedas,"ruedas. un ancho de ", self.__anchoChasis," y un largo de ",
              self.__largoChasis)
    
    def __chequeo_interno(self):
        print("realizando chequeo interno")

        self.gasolina="ok"
        self.aceite="mal"
        self.puertas="cerradas"

        if(self.gasolina=="ok" and self.aceite=="ok" and self.puertas=="cerradas"):
            return True
        else:
            return False



miCoche=Coche()

print(miCoche.arrancar(True))

miCoche.estado()


#print("el largo del coche es: ",miCoche.largoChasis)
#print("el coche tiene ",miCoche.ruedas," ruedas")
print("---------------------creamos el segundo objeto---------------------")

miCoche2=Coche()

print(miCoche2.arrancar(False))

miCoche2.estado()


#print("el largo del coche es: ",miCoche2.largoChasis)
#print("el coche tiene ",miCoche2.ruedas," ruedas")