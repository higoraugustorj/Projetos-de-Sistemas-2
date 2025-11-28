class Funcionario:
    def __init__(self, nome, salario_base):
        self.nome = nome
        self.salario_base = salario_base

    def calcular_salario(self):
        return self.salario_base * 0.9

    def mostrar_salario(self):
        salario = self.calcular_salario()
        print("\nNome Funcionario: ", self.nome)
        print("Salário: ", salario)

class Vendedor(Funcionario):
    def __init__(self, nome, salario_base, comissao):
        super().__init__(nome, salario_base)
        self.comissao = comissao

    def calcular_salario(self):
        return (self.salario_base * 0.9) + self.comissao

class Freelancer(Funcionario):
    def __init__(self, nome, dias_trabalhados, valor_dia):
        super().__init__(nome, 0)
        self.dias_trabalhados = dias_trabalhados
        self.valor_dia = valor_dia

    def calcular_salario(self):
        return self.dias_trabalhados * self.valor_dia