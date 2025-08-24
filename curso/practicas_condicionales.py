#Salario_presindente=int(input("introduce salaro presidente "))
#print("Salario presidente: " + str(Salario_presindente))

#Salario_director=int(input("introduce salaro director "))
#print("Salario director: " + str(Salario_director))

#Salario_jefe_area=int(input("introduce salaro jefe_area "))
#print("Salario area: " + str(Salario_jefe_area))

#Salario_administratico=int(input("introduce salaro administratico "))
#print("Salario administratico: " + str(Salario_administratico))

#if Salario_administratico<Salario_jefe_area<Salario_director<Salario_presindente:
 #   print("todo funciona")
#else:
 #   print("algo falla")




#Distancia_escuela=int(input("distancia del a escuela "))
#print(Distancia_escuela)

#numero_hermanos=int(input("numero de hermanos "))
#print(numero_hermanos)

#salario_familiar=int(input("salario anual bruto "))
#print(salario_familiar)

#if Distancia_escuela>40 and numero_hermanos>2 or salario_familiar<=20000:
#    print("tiene derecho")
#else:
#    print("no tiene derecho")


print("Asignatura optativas: informatica grafica - pruebas de software - usabilidad y accesibilidad")
opcion=input("escribe la asignatura escogida")

asignatura=opcion.lower()

if asignatura in ("informatica grafica","pruebas de software", "usabilidad y accesibilidad"):
    print("asignatura elegida"+asignatura)
else:
    print("no es valida")