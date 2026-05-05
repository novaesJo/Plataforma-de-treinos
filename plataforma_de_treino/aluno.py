import json
import os

from menu import segundo_menu

def criar_alunos():
    with open('bd.json', 'r+', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)

    aluno = str(input("QUAL SERÁ O NOME DO NOVO ALUNO?: "))
    idade = int(input("DIGITE A IDADE: "))
    altura = float(input("DIGITE SUA ALTURA EM METROS: "))
    peso = float(input("DIGITE SEU PESO EM KG: "))
    senha = input("DIGITE SUA SENHA PARA O ALUNO: ")

    dados[aluno] = {'idade': f'{idade} anos',
                    'altura': f'{altura} metros',
                    'peso': f'{peso} quilos',
                    'senha': f'{senha}'}
    
    
    print("=======================================================\n"
      "ALUNO CADASTRADO COM SUCESSO!\n"
      "=======================================================\n")

    with open("bd.json", "w+", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)
    from limpar_interface import limpar_tela
    limpar_tela()


def escolher_aluno():
    with open('bd.json', 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)

    if not dados:
            print("=======================================================")
            print("LISTA DE ALUNOS CADASTRADOS")
            print("=======================================================")
            print("Nenhum aluno foi cadastrado!")
            print("=======================================================")
            input("Pressione ENTER para retornar ao menu...")
            from limpar_interface import limpar_tela
            return limpar_tela()

    while True:
        print("=======================================================")
        print("LISTA DE ALUNOS CADASTRADOS")
        print("=======================================================")

        for nome in dados.keys():
            print(f'-{nome}\n')
        print("=======================================================")

        escolhido = str(input("DIGITE O NOME DO ALUNO ESCOLHIDO: "))

        if escolhido in dados.keys():
            from limpar_interface import limpar_tela
            limpar_tela()

            if validar_senha(escolhido):
                return segundo_menu(escolhido)
            else:
                from limpar_interface import limpar_tela
                limpar_tela()
                return
        else:
            from limpar_interface import limpar_tela
            limpar_tela()
            print("\n" + "x NOME NÃO CADASTRADO X\n")
            print("(Digite exatamente como foi cadastrado)\n")
            input("Pressione ENTER para retornar...")
            from limpar_interface import limpar_tela
            limpar_tela()
            break



def ver_dados(escolhido):

    if not validar_senha(escolhido):
        return

    print("=======================================================")
    print("LISTA DE DADOS DO ALUNO")
    print("=======================================================")

    with open('bd.json', 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)

    info = dados[escolhido]
    print(f"\nDados de {escolhido}")
    print(f"- Idade: {info['idade']}")
    print(f"- Altura: {info['altura']}")
    print(f"- Peso: {info['peso']}")
    print("=======================================================")
    input("Pressione ENTER para retornar...")
    from limpar_interface import limpar_tela
    limpar_tela()



def excluir_aluno():
    print("=======================================================")
    print("LISTA DE ALUNOS CADASTRADOS")
    print("=======================================================")

    with open('bd.json', 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)

        if not dados:
            print("Nenhum aluno foi cadastrado!")
            print("=======================================================")
            input("Pressione ENTER para retornar ao menu...")
            from limpar_interface import limpar_tela
            return limpar_tela()

    for nome in dados.keys():
        print(f'-{nome}\n')
    print("=======================================================")

    escolhido = str(input("DIGITE O NOME DO ALUNO A SER EXCLUIDO: "))

    if escolhido in dados.keys():
        if not validar_senha(escolhido):
            return

        del dados[escolhido]
        
        from limpar_interface import limpar_tela
        limpar_tela()

        with open("bd.json", "w+", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)

        print("=======================================================")
        print("ALUNO EXCLUIDO! LISTA ATUALIZADA:")
        print("=======================================================")

        for nome in dados.keys():
            print(f'-{nome}\n')

        input("Pressione ENTER para voltar...")
        limpar_tela()

    else:
        from limpar_interface import limpar_tela
        limpar_tela()
        print("\n" + "x NOME NÃO CADASTRADO X\n")
        input("Pressione ENTER...")
        from limpar_interface import limpar_tela
        limpar_tela()


def validar_senha(aluno):
    with open("bd.json", "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)

    senha_digitada = input("DIGITE A SENHA DO ALUNO: ")

    if senha_digitada == dados[aluno]["senha"]:
        from limpar_interface import limpar_tela
        limpar_tela()
        return True
    else:
        print("\nx SENHA INCORRETA x\n")
        input("Pressione ENTER para voltar...")
        return False


def edit_dados(escolhido):
    with open('bd.json', 'r+', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)

    senha_antiga = dados[escolhido]["senha"]

    idade = int(input(f"DIGITE UMA NOVA IDADE PARA '{escolhido}': "))
    altura = float(input(f"DIGITE UMA NOVA ALTURA EM METROS PARA '{escolhido}': "))
    peso = float(input(f"DIGITE UM NOVO PESO EM KG PARA '{escolhido}': "))

    dados[escolhido] = {
        'idade': f'{idade} anos',
        'altura': f'{altura} metros',
        'peso': f'{peso} quilos',
        'senha': senha_antiga
    }

    with open("bd.json", "w+", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)

    from limpar_interface import limpar_tela
    limpar_tela()

def imc(escolhido):
    with open('bd.json', 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)

    peso_json = dados[escolhido]["peso"].replace(" quilos", "")
    altura_json = dados[escolhido]["altura"].replace(" metros", "")

    peso = float(peso_json)
    altura = float(altura_json)

    imc = peso / (altura ** 2)
    print (f"{escolhido}, seu Índice de massa corporal é de: {imc:.2f}")
    print ("-------------------------------------------------------")
    input("Pressione ENTER para retornar ao menu...")
    from limpar_interface import limpar_tela
    limpar_tela()