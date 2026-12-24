class Worker:
    """
    Classe que cria um fucionario que recebe:
    nome->(str)
    role->(str)
    acess_code->(str)
    pay->(float)

    """
    def __init__(self, name='', dep='', role='', acess_code='', pay=''):
        self.name = name #nome do funcionário
        self.dep = dep #setor de trabalho
        self.role = role #cargo exercido
        self.acess_code = acess_code #código de acesso
        self.pay = pay #pagamento

    def __str__(self):
        #identificação do funcionário
        return (self.name, self.acess_code)

    def pay_raise(self, value):
        #aumento de salário
        self.pay += value

    def deduct_pay(self, value):
        #desconto no salário
        self.pay -= value

    def upd_role(self, role):
        #atualização de cargo
        self.role = role

    def upd_dep(self, dep):
        #atualização de departamento
        self.dep = dep