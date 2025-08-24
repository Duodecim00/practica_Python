class Areas: 

    def areaCuadrado(lado):
        '''Calcula el área de un cuadrado elevando al cuadrado
            el lado pasado por parametro .'''
        
        return "El area del cuadrado es: " + str(lado * lado)

    def areaTriangulo(base, altura):

        return "El area del triangulo es: " + str((base * altura) / 2)


help(Areas)