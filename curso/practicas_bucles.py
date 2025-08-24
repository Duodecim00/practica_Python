#for letra in "Pythom":
#    if letra=="h":
#        continuebb
#    print("viendo la letra: "+letra)


#nombre="pildoras informaticas"
#contador=0

#for i in nombre:
#    if i==" ":
#        continue
#    contador+=1
#print(contador)


email=input("instroduce email")

for i in email:
    if i=="@":
        arroba=True
        break
else:
    arroba=False

print(arroba)