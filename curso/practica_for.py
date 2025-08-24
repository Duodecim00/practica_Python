#contador=0
#miEmail=input("introduce correo: ")

#for i in miEmail:
#    if(i=="@" or i=="."):
#        contador=contador+1


#if contador==2:
#    print("correcto")
#else:
#    print("incorrecto")


#for i in range(5,50,6):
#    print(f"este es el valor {i}")

valido=False

email=input("introduce email: ")

for i in range(len(email)):
    if email[i]=="@":
        valido=True

if valido:
    print("email correcto")
else:
    print("email incorrecto")