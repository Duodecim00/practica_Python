class Empleado:
    def __init__(self, nombre, cargo, salario):
        self.nombre = nombre
        self.cargo = cargo
        self.salario = salario
    
    def __str__(self):
        return "{} que trabaja como {} tiene un salario de {} $".format(self.nombre, self.cargo, self.salario)
    


listaEmpleados = [    
    Empleado("Ana", "Gerente", 15585),
    Empleado("Luis", "Desarrollador", 12000),
    Empleado("Marta", "Diseñadora", 11000),
    Empleado("Carlos", "Analista", 13000),
    Empleado("Sofia", "Administrativa", 11500),
    Empleado("Pedro", "Soporte", 10500),
    Empleado("Laura", "Marketing", 12500),   
]


salarios_altos = filter(lambda empleado:empleado.salario > 12000, listaEmpleados) 

for empleado_salario in salarios_altos:
    print(empleado_salario)