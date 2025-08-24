#def evaluaEdad(edad):
#
#    if edad<0:
#        raise TypeError("no se permiten edades negativas")
#    if edad<20:
#        return "eres muy joven"
#    elif edad<40:
#        return "eres joven"
#    elif edad<65:
#        return "eres maduro"
#    elif edad<100:
#        return "cuidate..."
    
#print(evaluaEdad(-15))

import math

def calcuaRaiz(num1):

    if num1<0:
        raise ValueError("el numero no puede ser negativo")
    else:
        return math.sqrt(num1)
    
op1=(int(input("introduce numero")))

try:
    print(calcuaRaiz(op1))
except ValueError as ErrorDeNumeroNegativo:
    print(ErrorDeNumeroNegativo)

print("programa terminado")