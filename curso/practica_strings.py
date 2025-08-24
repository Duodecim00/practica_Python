#nombreUsuario=input("instroduce tu nombre de usuario")
#print("el nombre es: ",nombreUsuario.capitalize())

edad=input("Instroduce tu edad: ")

while(edad.isdigit()==False):
    print("por favor, introduce un numero")
    edad=input("Instroduce tu edad: ")

if (int(edad)<18):
    print("no puede pasar")
else:
    print("puede pasar")