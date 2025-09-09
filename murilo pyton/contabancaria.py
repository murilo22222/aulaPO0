class Contabancaria:
    def __init__(self, agencia , tipo_de_conta , numero_da_conta , saldo , pessoa ):
        self.agencia = agencia
        self.tipo_de_conta = tipo_de_conta
        self.numero_da_conta = numero_da_conta
        self.saldo = saldo
        self.pessoa = pessoa
    
    def exibir_saldo(self):
        print(f'saldo total= R$ {self.saldo}. 2f')
        
    def exibir_dados_pessoais(self):
        self.pessoa.exibir_dados_pessoais()
    
    def exibir_dados_da_conta(self):
        print(f'agencia: {self.agencia}')
        print(f'tipo de conta: {self.tipo_de_conta}')
        print(f'numero da conta:{self.numero_da_conta}')