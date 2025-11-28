from Funcionarios import *

funcionarios = [
    Funcionario("João", 3000),
    Vendedor("Maria", 2500, 500),
    Freelancer("Pedro", 20, 150)
]

print("Funcionários:")
for funcionario in funcionarios:
    funcionario.mostrar_salario()