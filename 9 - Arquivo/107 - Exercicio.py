from dataclasses import dataclass
import os
os.system('cls')

# ONDE OS DADOS SERÂO SALVOS.
ARQUIVO = 'gestao_clientes.csv'

@dataclass 
class Cliente:
    nome: str
    email: str
    telefone: str

def salvar_cliente():
    print('\n== CADASTRAR CLIENTE ==')
    try:
        cadastrar = Cliente(
        nome=input('Digite seu nome: '),
        email=input('Digite seu e-mail: '),
        telefone=input('Digite seu telefone: ')
    )
        with open(ARQUIVO, 'a') as arquivo_clientes:
            arquivo_clientes.write(f'{cadastrar.nome}, {cadastrar.email}, {cadastrar.telefone}')
            print('CLiente cadastrado com sucesso!')
    except ValueError:
        print('Algum daado informado não está correto, tente novamente!')

def mostrar_todos_clientes():
    try:
        print('\n== TODOS OS CLIENTE ==')
        lista_clientes = []
        with open(ARQUIVO, 'r') as arquivo_clientes:
            for linha in arquivo_clientes:
                nome , email, telefone = linha.strip().split(',')
                lista_clientes.append(Cliente(nome, email, telefone))
        for cliente in lista_clientes:
            print(f'Nome: {cliente.nome}')
            print(f'E-mail: {cliente.email}')
            print(f'Telefone: {cliente.telefone}')
            print('================================')
    except FileNotFoundError:
        print('Não foram inseridos dados.')


while True:
    print('''
=== GESTÃO DE CLIENTES ===
1 - CADASTRAR CLIENTE
2 - EXBIR TODOS OS CLIENTES
3 - SAIR
''')
    try:
        opcao = int(input('Digite a opção desejada: '))
    except ValueError:
        print('Formato errado de resposta, tente novamente...')
    print()
    match opcao:
        case 1:
            salvar_cliente()
        case 2:
            mostrar_todos_clientes()
        case 3:
            exit()
        case _:
            print('\nOpção inválida, tente novamente!')
    input('Pressione uma tecla para continuar...')
    os.system('cls')