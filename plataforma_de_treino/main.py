import json
import os


from aluno import criar_alunos, escolher_aluno, excluir_aluno
print("=======================================================\n"
      "SEJA BEM VINDO A PLATAFORMA DE TREINOS!")
def inicio():
    from limpar_interface import limpar_tela
    while True:
        print("=======================================================\n"
        "CADASTRE OU ESCOLHA UM ALUNO:\n"
        "=======================================================")
        print("[3] Cadastrar aluno\n"
              "[2] Escolher aluno\n"
              "[1] Excluir aluno\n"
              "[0] Sair\n")
        print("-------------------------------------------------------")
        pagina_aluno = str(input("Insira o N° da opção desejada: "))
        
        if pagina_aluno == "0":
            from limpar_interface import limpar_tela
            limpar_tela()
            while True:
                print ("QUER MESMO SAIR?")
                print("-------------------------------------------------------")
                confirmando = str(input("DIGITE 'SIM' OU 'NÃO': "))
                if confirmando.upper() == "SIM":
                    break
                elif confirmando.upper() == "NÃO":
                    limpar_tela()
                
            

                else:
                    print("\n"+ "RESPOSTA INVÁLIDA, CONFIRME NOVAMENTE\n")
            break

        elif pagina_aluno == "1":
            limpar_tela()
            excluir_aluno()

        elif pagina_aluno == "2":
            limpar_tela()
            escolher_aluno()
            

        elif pagina_aluno == "3":
            limpar_tela()
            criar_alunos()
        
        else:
            limpar_tela()
            print ("Insira uma opção válida em Numeros")
            print("-------------------------------------------------------")
            input("Pressione ENTER para retornar ao menu...")
            limpar_tela()

inicio()
