contatos_cadastrados = {}
contatos_cadastrados['Anderson da Silva Santos'] = {
    'Telefone': '(48) 99821-3111',
    'Email': 'projetoagenda@agenda.com',
    'Favorito': False
}

def Adicionar():
    #Variavel que vai cadastrar os usuarios de acordo com os parametros da função.
    cadastrar_nome = input('Digite o nome do contato que gostaria de adicionar:\n#')
    cadastrar_telefone = input('Digite o numero de telefone do contato:\n# ')
    cadastrar_email = input('Gostaria de cadastrar um e-mail ao contato?\n s/n\n#')
    cadastrar_email.lower()

   
    print('O contato {} foi cadastrado com sucesso!'.format(cadastrar_nome))

    #Variavel que vai perguntar ao usuario se quer adicionar o contato adicionado recentemente como favorito.
    cadastrar_favorito = input('Gostaria de adicionar o contato {} como favorito?\n#'.format(cadastrar_nome))
    
    contatos_cadastrados[cadastrar_nome] = {
        'Telefone': cadastrar_telefone,
        'Email': cadastrar_email,
        'Favorito': cadastrar_favorito
    }
    if cadastrar_email == 'n':
        contatos_cadastrados[cadastrar_nome]['Email'] = None
    if cadastrar_favorito == 'n':
        contatos_cadastrados[cadastrar_nome]['Favorito'] = False

    print(contatos_cadastrados)
    return



def Visualizar():
    print(f'Contatos salvos:\n{contatos_cadastrados}')


def Editar():
    dados_editar = input('Digite o nome do contato que gostaria de editar as informações\n#')
    dados_informacao = int(input('Digite a informação que gostaria de editar\n1. Telefone\n2.Email\n3.Favorito\n#'))
    if dados_informacao == 1:
        novo_telefone = input('Digite o novo número de telefone\n#')
        contatos_cadastrados[dados_editar] ['Telefone'] = novo_telefone
        print(f'A atualização feita no contato {dados_editar} foi feita com sucesso.\n Telefone atual: {novo_telefone}')
    if dados_informacao == 2:
        dados_editar
        if contatos_cadastrados[dados_editar]['Email'] != None:
            novo_email = input('Digite o novo email\n#')
            contatos_cadastrados[dados_editar] ['Email'] = novo_email
            print(f'A atualização feita no contato {dados_editar} foi feita com sucesso.\n Email atual: {novo_email}')
            print(contatos_cadastrados)
        else:
            print('Não existe um e-mail cadastrado no contato {}'.format(dados_editar))
    if dados_informacao == 3 and contatos_cadastrados[dados_editar]['Favorito'] != False:
        contatos_cadastrados[dados_editar]['Favorito'] = True
        print(f'O contato {dados_editar} foi adicionado como favorito')
        print(contatos_cadastrados)

        
def Apagar():
    try:
        dados_editar = input('Digite o nome do contato que gostaria de deletar:\n#')
        del contatos_cadastrados[dados_editar]
        print('O contato {} foi deletado com sucesso!')
    except:
        print('Ocorreu um erro. Tente novamente digitando o contato correto.')
        Menu()




def Menu():
    try:
        print('=' * 30)
        print('MENU DE OPÇÕES')
        print('=' * 30)
        print('1. ADICIONAR UMA NOVA PESSOA NA AGENDA')
        print('2. VISUALIZAR CONTATOS DA AGENDA')
        print('3. EDITAR CONTATOS DA AGENDA')
        print('4. APAGAR CONTATOS DA AGENDA') 
        print('5. MARCAR/DESMARCAR CONTATOS COMO FAVORITO')
        print('6. VISUALIZAR CONTATOS MARCADOS COMO FAVORITO')

        dados_menu = int(input('\nDigite a opção desejada:\n#'))

    except ValueError:
        print('Por favor. Digite um número para selecionar as opções')
        Menu()
    if dados_menu == 1:
        Adicionar()
    elif dados_menu == 2:
        Visualizar()
    elif dados_menu == 3:
        Editar()
    elif dados_menu == 4:
        Apagar()
    elif dados_menu == 5:
        dados = input('Digite o nome do contato que gostaria de marcar ou desmarcar como favorito.')
    if contatos_cadastrados[dados]['Favorito'] != False:
        contatos_cadastrados[dados]['Favorito'] = True
    else:
        contatos_cadastrados[dados['Favorito']] = False

    elif dados_menu == 6:
        print('Contatos favoritos:')

        for nome, contato in contatos_cadastrados.items():
            if contato['Favorito'] == True:
                print(nome)
                print(contato)

        
Menu()