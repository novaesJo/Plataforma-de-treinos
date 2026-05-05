import json
import os


def segundo_menu(escolhido):
    from limpar_interface import limpar_tela
    print(f"\nOLÁ, VOCÊ ESCOLHEU O ALUNO: {escolhido}")
    while True:
        print("=======================================================\n"
        f"{escolhido}, OQUE VOCÊ DESEJA:\n"
              "=======================================================")
        print("[5] - Cadastrar Treinos\n"
              "[4] - Ver Treinos\n"
              "[3] - Ver Dados\n"
              "[2] - Ver o IMC (Novo!)\n"
              "[1] - Atualizar\n"
              "[0] - Voltar")
        print("-------------------------------------------------------")
        pagina_aluno = str(input("Insira o Nº da opção: "))

        if pagina_aluno == "5":
            limpar_tela()
            from treino import cadastrar_treino
            cadastrar_treino(escolhido)

        elif pagina_aluno == "4":
            limpar_tela()
            from treino import ver_treinos
            ver_treinos(escolhido)

        elif pagina_aluno == "3":
            limpar_tela()
            from aluno import ver_dados
            ver_dados(escolhido)

        elif pagina_aluno == "2":
            limpar_tela()
            from aluno import imc
            imc(escolhido)

        elif pagina_aluno == "1":
            limpar_tela()
            atualizar(escolhido)

        elif pagina_aluno == "0":
            limpar_tela()
            break

        else:
            print ("Insira uma opção válida em Numeros")
            print("-------------------------------------------------------")
            input("Pressione ENTER para retornar ao menu...")
            limpar_tela()

def atualizar(escolhido):
    from limpar_interface import limpar_tela
    while True:
        print("=======================================================\n"
              "OQUE VOCÊ DESEJA ATUALIZAR\n"
              "=======================================================")
        print("[2] - Treinos\n"
              "[1] - Dados\n"
              "[0] - Voltar")
        print("-------------------------------------------------------")
        opção_atualizar = str(input("Insira o Nº da opção: "))

        if opção_atualizar == "2":
            limpar_tela()
            while True:
                print("=======================================================\n"
                      "OPÇÔES DE ATUALIZAÇÂO EM TREINOS\n"
                      "=======================================================")
                print("[5] - Renomear Treino\n"
                      "[4] - Excluir Treino\n"
                      "-------------------------\n"
                      "[3] - Adicionar Exercício\n"
                      "[2] - Editar Exercício\n"
                      "[1] - Excluir Exercicio\n"
                      "[0] - Voltar")
                print("-------------------------------------------------------")
                opção_editar = str(input("Insira o Nº da opção: "))
                if opção_editar == "5":
                    limpar_tela()
                    from treino import renomear_treino
                    renomear_treino(escolhido)

                if opção_editar == "4":
                    limpar_tela()
                    from treino import excluir_treino
                    excluir_treino(escolhido)

                if opção_editar == "3":
                    limpar_tela()
                    from exercicio import adicionar_exercicio
                    adicionar_exercicio(escolhido)

                if opção_editar == "2":
                    limpar_tela()
                    from exercicio import editar_exercício
                    editar_exercício(escolhido)

                if opção_editar == "1":
                    limpar_tela()
                    from exercicio import excluir_exercicios
                    excluir_exercicios(escolhido)

                if opção_editar == "0":
                    limpar_tela()
                    break
                # else:
                #     print ("Insira uma opção válida em Numeros")
                #     print("-------------------------------------------------------")
                #     input("Pressione ENTER para retornar ao menu...")
                #     limpar_tela()

        elif opção_atualizar == "1":
            limpar_tela()
            from aluno import edit_dados
            edit_dados(escolhido)

        elif opção_atualizar == "0":
            limpar_tela()
            break
        else:
            print ("Insira uma opção válida em Numeros")
            print("-------------------------------------------------------")
            input("Pressione ENTER para retornar ao menu...")
            limpar_tela()