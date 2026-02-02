from time import sleep

def apresentacao():
    '''
    exibe a apresentação do sistema de login
    '''

    print("="*40)
    print("Bem-Vindo(a)!".center(40))
    print("=" * 40)

def opcoes():
    '''
    opcoes do usuario ao entrar no sistema
    '''
    print("[1] Criar conta\n[2] Entrar\n[3] Esqueci minha senha\n[4]Sair")

def resposta():
    '''
    reposta do usuario que irá chamar uma função
    '''

    lista_dados = []
    while True:
        opcoes()
        resp = input("Sua opção:")
        if resp == "1":
            '''
            cria a conta e adiciona os dados para a lista_dados
            '''
            info_user = criar_conta()
            lista_dados.append(info_user)
        elif resp == "2":
            verificar(lista_dados)
        elif resp == "3":
            recuperar_senha(lista_dados)
        elif resp == "4":
            print('Encerrando programa...')
            sleep(0.5)
            break
        else:
            print("Opção inválida. Tente novamente.")

def criar_conta():
    dados = {}
    while True:
        username = input("Usuário:")
        '''o username precisa começar com uma letra
        '''
        if not username[0].isalpha():
            print("Usuário inválido. Tente novamente.")

        else:
            break

    while True:
        password = input("Digite sua senha: ")
        if len(password) < 4:
            print("Senha fraca. Por favor, digite uma senha mais forte.")
            continue
        else:
            '''
            confirmação da senha digitada'''
            confirm_password = input("Confirme a senha: ")
            if password != confirm_password:
                print("As senhas não correspondem. Digite novamente.")
            else:
                '''
                os dados são retornados'''
                dados['usuario'] = username
                dados['senha'] = password
                print("="*40)
                print("Conta criada com sucesso!")
                print("="*40)
                return dados


def entrar(lista):
    resposta_user = input("Usuário: ")
    for usuario in lista:
        if  resposta_user not in usuario['usuario']:
            print("Não encontramos nenhum usuário com este nome, por favor tente novamente.")
            continue
        else:
            resposta_senha = input("Senha: ")
            for usuario in lista:
                if resposta_senha not in usuario['senha']:
                    print('Senha inválida.')
                else:
                    print("="*40)
                    print('Login realizado com sucesso!')
                    print("="*40)

def verificar(lista):
    '''
    verificação de contas criadas, se < 1 então não existem contas criadas
    :param lista:
    :return:
    '''
    if len(lista) < 1:
        print("Parece que você não realizou nenhum cadastro, gostaria de criar uma conta agora?\n1 [SIM]\n2 [NÃO]")
        print("="*40)
        while True:
            resp = input("Sua resposta: ")
            if resp == "1":
                criar_conta()

            elif resp == "2":
                print("Encerrando programa...")
                sleep(0.5)
                break
            else:
                print("resposta inválida. Por favor, tente novamente.")
                continue
    else:
        entrar(lista)


def recuperar_senha(lista):
    print("=" * 80)
    print('Para recuperar sua senha, digite seu nome de usuário no campo abaixo.')
    print("=" * 80)
    
    while True:
        resp_user = input('Usuário:')
        for usuario in lista:
            if resp_user not in usuario['usuario']:
                print('Não encontramos o nome de usuário digitado, por favor, tente novamente.')
            else:
                while True:
                    print("=" * 40)
                    nova_senha = input('Digite sua nova senha: ')
                    nova_senha_confirm = input('Confirme sua senha: ')
                    if nova_senha_confirm != nova_senha:
                        print('As senhas  não correspondem.')
                    else:
                        usuario['senha'] = nova_senha
                        print("=" * 40)
                        print('Senha alterada com sucesso!')
                        print("=" * 40)
                        break
        break