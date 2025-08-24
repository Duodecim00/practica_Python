class Coche():
    def desplazamiento(self):
        print("me desplazo utilizando cuatro ruedas")

class Moto():
    def desplazamiento(self):
        print("me desplazo utilizando dos ruedas")

class Camion():
    def desplazamiento(self):
        print("me desplazo utilizando seis ruedas")


def desplazamientoVehiculo(vehiculo):
    vehiculo.desplazamiento()

miVehiculo=Moto()

desplazamientoVehiculo(miVehiculo)

#miVehiculo=Moto()
#miVehiculo.desplazamiento()

#miVehiculo2=Coche()
#miVehiculo2.desplazamiento()

#miVehiculo3=Camion()
#miVehiculo3.desplazamiento()