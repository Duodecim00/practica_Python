def divide():

    try:
        op1=(float(input("introduce le primer numero: ")))

        op2=(float(input("introduce le segundo numero: ")))

        print("la divicion es: "+ str(op1/op2))
    except ValueError:
        print("valor introducido invalido")

    except ZeroDivisionError:
        print("no se puede dividir entre 0")

    finally:
        print("calculo finalizado")
 


divide()