print("programa para comparar 2 valores y ver cual es mas grande")

primerValor=int(input("primer numero"))
segundoValor=int(input("segundo numero"))

def DevuelveMax(A,B):
    if A<B:
        print(" el muero mas grande es "  + str(B))
    elif A>B:
        print(" el muero mas grande es "  + str(A))
    else:
        print(str(A) + " y " + str(B) + " son iguales")


print(DevuelveMax(primerValor,segundoValor))

