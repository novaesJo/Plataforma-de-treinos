import json
import os


def cadastrar_treino(escolhido):
    print("=======================================================\n"
      "VAMOS CADASTRAR UM TREINO!")
    print("-------------------------------------------------------")
    with open('bd.json', 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)
    if escolhido in dados:
        treino = str(input("Qual será o nome do seu treino (Ex: Treino A): "))
        dados[escolhido][treino] = {}
        from limpar_interface import limpar_tela
        limpar_tela()

    with open('bd.json', 'w+', encoding='utf-8') as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)
    
    from exercicio import cadastrar_exercicio1
    cadastrar_exercicio1(escolhido, treino)


def ver_treinos(escolhido):
    print("=======================================================")
    print("LISTA DE TREINOS DO ALUNO")
    print("=======================================================")
    with open('bd.json', 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)
    if escolhido in dados:
        aluno = dados[escolhido]

        treinos = [chave for chave in aluno.keys() if "Treino" in chave]

        if treinos:
            for treino in treinos:
                print(f"- {treino}")
            print("-------------------------------------------------------")
            treino_escolhido = input("Insira o nome do treino que deseja ver: ").strip()
            if treino_escolhido in treinos:
                from limpar_interface import limpar_tela
                limpar_tela()
                from exercicio import ver_exercicios
                ver_exercicios(escolhido, treino_escolhido)
            else:
                from limpar_interface import limpar_tela
                limpar_tela()
                print ("Esse treino é inválido!\n")
                print("-------------------------------------------------------")
                print ("(Lembre-se de sempre inserir o nome do treino no formato em que foi cadastrado)\n")
                input("Pressione ENTER para retornar ao menu...")
                limpar_tela() 
        else:
            print("Nenhum treino cadastrado para este aluno.\n")
            input("Pressione ENTER para retornar ao menu...")
            from limpar_interface import limpar_tela
            limpar_tela() 

    else:
        print("Aluno não encontrado no banco de dados X")
        input("Pressione ENTER para retornar ao menu...")
        from limpar_interface import limpar_tela
        limpar_tela()


def excluir_treino(escolhido):
    from limpar_interface import limpar_tela
    print("=======================================================")
    print("LISTA DE TREINOS DO ALUNO")
    print("=======================================================")
    with open('bd.json', 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)
    if escolhido in dados:
        aluno = dados[escolhido]

        treinos = [chave for chave in aluno.keys() if "Treino" in chave]

        if treinos:
            for treino in treinos:
                print(f"- {treino}")
            print("-------------------------------------------------------")
            treino_escolhido = input("Insira o nome do treino que deseja excluir: ").strip()
            if treino_escolhido in treinos:
                limpar_tela()
                del dados[escolhido][treino_escolhido]
                with open('bd.json', 'w+', encoding='utf-8') as arquivo:
                    json.dump(dados, arquivo, indent=4, ensure_ascii=False)

                print("=======================================================")
                print("LISTA DE TREINOS DISPONÍVEIS")
                print("=======================================================")
                with open('bd.json', 'r', encoding='utf-8') as arquivo:
                    dados = json.load(arquivo)
                if escolhido in dados:
                    aluno = dados[escolhido]

                    treinos = [chave for chave in aluno.keys() if "Treino" in chave]

                    for treino in treinos:
                        print(f"- {treino}")
                    print("=======================================================")
                    input("Insira ENTER para retornar ao menu...")
                    limpar_tela()
            else:
                limpar_tela()
                print ("Esse treino é inválido, insira um treino válido para ser excluido")


def renomear_treino(escolhido):
    from limpar_interface import limpar_tela
    print("=======================================================")
    print("LISTA DE TREINOS DO ALUNO")
    print("=======================================================")
    with open('bd.json', 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)
    if escolhido in dados:
        aluno = dados[escolhido]

        treinos = [chave for chave in aluno.keys() if "Treino" in chave]

        if treinos:
            for treino in treinos:
                print(f"- {treino}")
            print("-------------------------------------------------------")
            treino_escolhido = input("Insira o nome do treino que deseja renomear: ").strip()
            if treino_escolhido in treinos:
                limpar_tela()
                novo_nome = str(input("Qual será o novo nome do seu treino (Ex: Treino A): "))
                dados[escolhido][novo_nome] = dados[escolhido].pop(treino_escolhido)
                with open('bd.json', 'w+', encoding='utf-8') as arquivo:
                    json.dump(dados, arquivo, indent=4, ensure_ascii=False)
                limpar_tela()
                print ("Treino renomeado com sucesso!")
                print("-------------------------------------------------------")
                input("Pressione ENTER para retornar ao menu de atualizações...")
                limpar_tela()

            else:
                print("Esse treino é inválido, insira um treino válido para ser renomeado")
                print("-------------------------------------------------------")
                input("Pressione ENTER para retornar ao menu de atualizações...")
                limpar_tela()
        else:
            limpar_tela()
            print(f"Não existe nenhum treino no usúario: {escolhido}")
            print("-------------------------------------------------------")
            input("Pressione ENTER para retornar ao menu de atualizações...")
            limpar_tela()