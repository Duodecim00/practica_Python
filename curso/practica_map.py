class Empleado:
    def __init__(self, nombre, cargo, salario):
        self.nombre = nombre
        self.cargo = cargo
        self.salario = salario
    
    def __str__(self):
        return "{} que trabaja como {} tiene un salario de {} $".format(self.nombre, self.cargo, self.salario)
    


listaEmpleados = [    
    Empleado("Ana", "Gerente", 5585),
    Empleado("Luis", "Desarrollador", 3000),
    Empleado("Marta", "Diseñadora", 3600),
    Empleado("Carlos", "Analista", 4250),
    Empleado("Sofia", "Administrativa", 3700),
    Empleado("Pedro", "Soporte", 2500),
    Empleado("Laura", "Marketing", 2900),   
]

def calculo_comicion(empleado):
    if (empleado.salario <= 4000):
        empleado.salario = empleado.salario * 1.03

    return empleado

listaEmpleadosComicion = map(calculo_comicion, listaEmpleados)

for empleado in listaEmpleadosComicion:
    print(empleado)