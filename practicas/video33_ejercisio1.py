mailUsuario=input("introduce direccion de email: ")

arroba=mailUsuario.count('@')

if (arroba!=1 or mailUsuario.rfind('@')==(len(mailUsuario)-1) or mailUsuario.find('@')==0):
    print("mail incorrecto")
else:
    print("mail correcto")