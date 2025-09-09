from contabancaria import ContaBancaria
from pessoa import Pessoa


cliente = Pessoa ('murilo', 'Autran', '0000000000')
conta = ContaBancaria 

def exibir_dados_pessoais(self):
    print(f'Nome: {self.nome_completo}')
    print(f'CPF: {self.cpf}')
    print(f'email:{self.email}')
    print(f'telefone:{self.telefone}')