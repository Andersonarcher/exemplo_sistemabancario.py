# App Bancario - While, If, print e input

op = -1
senha_correta = 2018

while op != 0:
    op = int(input("\n[0] Sair \n[1] Saque \n[2] Extrato \nEscolha: "))

    if op == 1:
        saque = int(input("\n[1] Deseja prosseguir? SIM! \n[0] NAO, Cancelar \nEscolha: "))
        if saque == 1:
            senha = int(input("Insira sua senha de 4 digitos: "))
            if senha == senha_correta:
                print("Saque sendo efetuado...")
                print("Concluido com sucesso!")
            else:
                print("Senha invalida, nao podemos prosseguir")
        else:
            print("Saque cancelado")

    elif op == 2:
        senha = int(input("Insira sua senha de 4 digitos: "))
        if senha == senha_correta:
            print("Extrato emitido com sucesso")
        else:
            print("Senha invalida, tente novamente mais tarde")

    elif op == 0:
        print("Saindo da plataforma...")

    else:
        print("Opcao invalida, tente novamente")
