#edad=int(input("introduce tu edad"))

#while edad<0 or edad>100:
#    print("has introducido una edad incorrecta ")
#    edad=int(input("intetna otra vez: "))

#print("gracias por colaborar ")
#print("edad del aspirante"+str(edad))

import math

print("calculo de raiz cuadrada")
numero=int(input("introduce numero: "))

intentos=0

while numero<0:
    print("no se puede hallar la raiz de un numero negativo")

    if intentos==2:
        print("has consumido todos los intentos")
        break;

    numero=int(input("introduce numero: "))
    if numero<0:
        intentos=intentos+1

if intentos<2:
    solucion=math.sqrt(numero)
    print("la raiz cuadrada de "+str(numero)+" es "+str(solucion))