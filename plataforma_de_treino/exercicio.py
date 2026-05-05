import json
import os


def cadastrar_exercicio1(escolhido, treino):
    from limpar_interface import limpar_tela
    limpar_tela()

    if not os.path.exists('bd.json'):
        with open('bd.json', 'w', encoding='utf-8') as arquivo:
            json.dump({}, arquivo, ensure_ascii=False, indent=4)

    with open('bd.json', 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)


    if escolhido not in dados:
        print("Aluno não encontrado no banco de dados.")
        return

    if treino not in dados[escolhido]:
        print("Treino não encontrado para esse aluno.")
        return

    print("=======================================================\n"
          "VAMOS CADASTRAR UM EXERCÍCIO!\n"
          "=======================================================\n")
    exercicio = input("Digite o nome do exercício desejado: ").strip()
    limpar_tela()

    while True:
        print("\n TIPOS DE EXERCÍCIO\n"
            "[2] - Força       (Ganho de força muscular, incluindo exercícios anaeróbicos)\n"
            "[1] - Resistência (Ganho de resistência muscular, incluindo exercícios aeróbicos)\n"
            "[0] - Funcional   (Ganho de mobilidade física, incluindo exercícios de equilíbrio)\n")
        print("-------------------------------------------------------")
        tipo_exercicio = str(input("Insira o Nº da opção desejada: ")).strip()
        if tipo_exercicio == "0":
            tipo_exercicio = "Funcional"
            break
        elif tipo_exercicio == "1":
            tipo_exercicio = "Resistência"
            break
        elif tipo_exercicio == "2":
            tipo_exercicio = "Força"
            break
        else:
            print("Digite um Numero válido")
            print("-------------------------------------------------------")

    limpar_tela()
    
    while True:
        print("\nTIPOS DE DURAÇÃO DO EXERCÍCIO\n"
          "[1] - Tempo     (Medido por Minutos/Série)\n"
          "[0] - Repetição (Medido por Repetições/Série)\n")
        print("-------------------------------------------------------")
        
        tipo_duracao = str(input("Insira o Nº da opção desejada: ")).strip()
        limpar_tela()
        if tipo_duracao == "1":
            try:
                serie = int(input("Insira a quantidade de séries deste exercício (em números): ").strip())
                limpar_tela()
                duracao = float(input("Insira o tempo de duração da série (em minutos): ").strip())
                duracao_horas = duracao/60
                tipo_duracao = "Tempo"
                
                limpar_tela()
                quer_velo = str(input("QUER ADICIONAR VELOCIDADE MÉDIA?\nDIGITE 'SIM' OU 'NÃO':"))
                limpar_tela()
                if quer_velo.upper() == "SIM":
                    distância = float(input("indique uma distânica esperada (em quilometros): "))
                    entrada = {
                        'Tipo de Exercício': tipo_exercicio,
                        'Tipo de Duração': tipo_duracao,
                        'Duração': f'{serie} Séries de {duracao} Minutos',
                        'Velocidade Média': f'{distância/duracao_horas} Km/h'
                    }
                elif quer_velo.upper() == "NÃO":
                    entrada = {
                        'Tipo de Exercício': tipo_exercicio,
                        'Tipo de Duração': tipo_duracao,
                        'Duração': f'{serie} Séries de {duracao} Minutos'
                    }

            except ValueError: 
                print("\nEntrada inválida — insira números inteiros. Tente novamente.\n")
                continue

        elif tipo_duracao == "0":
            try:
                serie = int(input("Insira a quantidade de séries deste exercício (em números): ").strip())
                duracao = int(input("Insira a quantidade de repetições da série: ").strip())
                tipo_duracao = "Repetição"
                
                limpar_tela()
                quer_peso = str(input("QUER ADICIONAR UM PESO?\nDIGITE 'SIM' OU 'NÃO':"))
                limpar_tela()
                if quer_peso.upper() == "SIM":
                    peso = float(input("indique o peso do exercício (em quilos): "))
                    entrada = {
                        'Tipo de Exercício': tipo_exercicio,
                        'Tipo de Duração': tipo_duracao,
                        'Duração': f'{serie} Série(s) de {duracao} Repetições',
                        'Peso':f'Carga de {peso} quilos'
                    }
                elif quer_peso.upper() == "NÃO":
                    
                    entrada = {
                        'Tipo de Exercício': tipo_exercicio,
                        'Tipo de Duração': tipo_duracao,
                        'Duração': f'{serie} Série(s) de {duracao} Repetições'
                    }
            except ValueError:
                print("\nEntrada inválida — insira números inteiros. Tente novamente.\n")
                continue
        else:
            print("Digite um Numero válido")
            print("-------------------------------------------------------")

        dados[escolhido][treino][exercicio] = entrada

        with open('bd.json', 'w', encoding='utf-8') as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)
        
        limpar_tela()
        print(f"Exercício '{exercicio}' adicionado ao treino '{treino}' de '{escolhido}'.")
        print ("=======================================================================")
        break
    mais_exercícios = str(input("Quer cadastrar mais exercícios?\n" \
                                "Digite 'SIM' ou 'NÃO': "))
    if mais_exercícios.upper() == "SIM":
        
        limpar_tela()
        return cadastrar_exercicio1(escolhido, treino)
    if mais_exercícios.upper() == "NÃO":
        
        limpar_tela()
        from menu import segundo_menu
        return segundo_menu(escolhido)
    

def ver_exercicios(escolhido, treino_escolhido):
    print("=======================================================")
    print(f"DETALHES DO {treino_escolhido}")
    print("=======================================================")

    with open('bd.json', 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)

    encontrado = False 

    for nome_aluno, info_aluno in dados.items():
        if treino_escolhido in info_aluno:
            treino = info_aluno[treino_escolhido]
            encontrado = True

            for nome_exercicio, detalhes in treino.items():
                print(f"- {nome_exercicio}")
                print(f"    Tipo de Exercício: {detalhes['Tipo de Exercício']}")
                print(f"    Tipo de Duração:   {detalhes['Tipo de Duração']}")
                print(f"    Duração:           {detalhes['Duração']}")

                if 'Peso' in detalhes:
                    print(f"    Peso:              {detalhes['Peso']}")
                elif 'Velocidade Média' in detalhes:
                    print(f"    Velocidade Média:  {detalhes['Velocidade Média']}")
                print("-------------------------------------------------------")
            break

    if not encontrado:
        print("Treino não encontrado no banco de dados.")
        print("=======================================================")

    input("Pressione ENTER para retornar ao menu...")
    from limpar_interface import limpar_tela
    limpar_tela()


import json
from limpar_interface import limpar_tela 


def excluir_exercicios(escolhido):
    print("=======================================================")
    print("LISTA DE TREINOS DO ALUNO")
    print("=======================================================")

    with open('bd.json', 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)

    if escolhido not in dados:
        print("Aluno não encontrado no banco de dados.")
        print("=======================================================")
        input("Insira ENTER para retornar ao menu...")
        limpar_tela()
        return

    aluno = dados[escolhido]


    treinos = [nome for nome in aluno.keys() if nome.startswith("Treino")]

    if not treinos:
        print("Este aluno não possui treinos cadastrados.")
        print("=======================================================")
        input("Insira ENTER para retornar ao menu...")
        limpar_tela()
        return

    for treino in treinos:
        print(f"- {treino}")
    print("=======================================================")

    treino_escolhido = input("Insira o nome do treino que deseja ver: ").strip()

    if treino_escolhido not in aluno:
        print("Treino não encontrado.")
        print("=======================================================")
        input("Insira ENTER para retornar ao menu...")
        limpar_tela()
        return

    treino = aluno[treino_escolhido]

    limpar_tela()

    print("=======================================================")
    print(f"DETALHES DO {treino_escolhido}")
    print("=======================================================")

    for nome_exercicio, detalhes in treino.items():
        print(f"- {nome_exercicio}")
        print(f"    Tipo de Exercício: {detalhes['Tipo de Exercício']}")
        print(f"    Tipo de Duração:   {detalhes['Tipo de Duração']}")
        print(f"    Duração:           {detalhes['Duração']}")
        if 'Peso' in detalhes:
            print(f"    Peso:              {detalhes['Peso']}")
        elif 'Velocidade Média' in detalhes:
            print(f"    Velocidade Média:  {detalhes['Velocidade Média']}")
        print("-------------------------------------------------------")

    exercicio_excluido = input("Insira o nome do exercício a ser excluído: ").strip()

    if exercicio_excluido in treino:
        del treino[exercicio_excluido]
        dados[escolhido][treino_escolhido] = treino

        with open('bd.json', 'w', encoding='utf-8') as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)

        limpar_tela()

        print("=======================================================")
        print(f"DETALHES DO {treino_escolhido}")
        print("=======================================================")

        if treino:
            for nome_exercicio, detalhes in treino.items():
                print(f"- {nome_exercicio}")
                print(f"    Tipo de Exercício: {detalhes['Tipo de Exercício']}")
                print(f"    Tipo de Duração:   {detalhes['Tipo de Duração']}")
                print(f"    Duração:           {detalhes['Duração']}")
                if 'Peso' in detalhes:
                    print(f"    Peso:              {detalhes['Peso']}")
                elif 'Velocidade Média' in detalhes:
                    print(f"    Velocidade Média:  {detalhes['Velocidade Média']}")
                print("-------------------------------------------------------")
        else:
            print("Não há mais exercícios disponíveis neste treino.")
            print("-------------------------------------------------------")
    else:
        limpar_tela()
        print("Exercício não encontrado neste treino.")
        print("=======================================================")

    input("Insira ENTER para retornar ao menu...")
    limpar_tela()


def editar_exercício(escolhido):
    from limpar_interface import limpar_tela
    print("=======================================================")
    print("LISTA DE TREINOS DO ALUNO")
    print("=======================================================")

    with open('bd.json', 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)

    if escolhido not in dados:
        limpar_tela()
        print("Aluno não encontrado no banco de dados.")
        print("-------------------------------------------------------")
        input("Insira ENTER para retornar ao menu...")
        limpar_tela()
        return

    aluno = dados[escolhido]


    treinos = [nome for nome in aluno.keys() if nome.startswith("Treino")]

    if not treinos:
        limpar_tela()
        print("Este aluno não possui treinos cadastrados.")
        print("-------------------------------------------------------")
        input("Insira ENTER para retornar ao menu...")
        limpar_tela()
        return

    for treino in treinos:
        print(f"- {treino}")
    print("=======================================================")

    treino_escolhido = input("Insira o nome do treino que deseja ver: ").strip()

    if treino_escolhido not in aluno:
        limpar_tela()
        print("Treino não encontrado.")
        print("-------------------------------------------------------")
        input("Insira ENTER para retornar ao menu...")
        limpar_tela()
        return

    treino = aluno[treino_escolhido]

    limpar_tela()

    print("=======================================================")
    print(f"DETALHES DO {treino_escolhido}")
    print("=======================================================")

    for nome_exercicio, detalhes in treino.items():
        print(f"- {nome_exercicio}")
        print(f"    Tipo de Exercício: {detalhes['Tipo de Exercício']}")
        print(f"    Tipo de Duração:   {detalhes['Tipo de Duração']}")
        print(f"    Duração:           {detalhes['Duração']}")
        if 'Peso' in detalhes:
            print(f"    Peso:              {detalhes['Peso']}")
        elif 'Velocidade Média' in detalhes:
            print(f"    Velocidade Média:  {detalhes['Velocidade Média']}")
        print("-------------------------------------------------------")

    exercicio_editado = str(input("Insira o nome do exercício a ser editado: ")).strip()



    if exercicio_editado in treino:
        limpar_tela()
        print("=======================================================\n"
        f"VAMOS EDITAR O EXERCÌCIO: {exercicio_editado}\n"
        "=======================================================\n")

        while True:
            print("\n TIPOS DE EXERCÍCIO\n"
                "[2] - Força       (Ganho de força muscular, incluindo exercícios anaeróbicos)\n"
                "[1] - Resistência (Ganho de resistência muscular, incluindo exercícios aeróbicos)\n"
                "[0] - Funcional   (Ganho de mobilidade física, incluindo exercícios de equilíbrio)\n")
            tipo_exercicio = str(input("Insira o Nº da opção desejada: ")).strip()
            if tipo_exercicio == "0":
                tipo_exercicio = "Funcional"
                break
            elif tipo_exercicio == "1":
                tipo_exercicio = "Resistência"
                break
            elif tipo_exercicio == "2":
                tipo_exercicio = "Força"
                break
            else:
                print("Digite um Numero válido")
                print("-------------------------------------------------------")

        limpar_tela()
        prosseguir = True
        while prosseguir == True:
            print("\nTIPOS DE DURAÇÃO DO EXERCÍCIO\n"
            "[1] - Tempo     (Medido por Minutos/Série)\n"
            "[0] - Repetição (Medido por Repetições/Série)\n")
            print("-------------------------------------------------------")
            
            tipo_duracao = str(input("Insira o Nº da opção desejada: ")).strip()
            limpar_tela()
            if tipo_duracao == "1":
                try:
                    serie = int(input("Insira a quantidade de séries deste exercício (em números): ").strip())
                    limpar_tela()
                    duracao = float(input("Insira o tempo de duração da série (em minutos): ").strip())
                    duracao_horas = duracao/60
                    tipo_duracao = "Tempo"
                    
                    limpar_tela()
                    quer_velo = str(input("QUER ADICIONAR VELOCIDADE MÉDIA?\nDIGITE 'SIM' OU 'NÃO':"))
                    limpar_tela()
                    if quer_velo.upper() == "SIM":
                        distância = float(input("indique uma distânica esperada (em quilometros): "))
                        entrada = {
                            'Tipo de Exercício': tipo_exercicio,
                            'Tipo de Duração': tipo_duracao,
                            'Duração': f'{serie} Séries de {duracao} Minutos',
                            'Velocidade Média': f'{distância/duracao_horas} Km/h'
                        }
                    elif quer_velo.upper() == "NÃO":
                        entrada = {
                            'Tipo de Exercício': tipo_exercicio,
                            'Tipo de Duração': tipo_duracao,
                            'Duração': f'{serie} Séries de {duracao} Minutos'
                        }
                    # dados[escolhido][treino_escolhido].pop(exercicio_editado, None)
                    dados[escolhido][treino_escolhido][exercicio_editado] = entrada
                    prosseguir = False
                except ValueError: 
                    print("\nEntrada inválida — insira números inteiros. Tente novamente.\n")
                    continue

            elif tipo_duracao == "0":
                try:
                    serie = int(input("Insira a quantidade de séries deste exercício (em números): ").strip())
                    duracao = int(input("Insira a quantidade de repetições da série: ").strip())
                    tipo_duracao = "Repetição"
                    
                    limpar_tela()
                    quer_peso = str(input("QUER ADICIONAR UM PESO?\nDIGITE 'SIM' OU 'NÃO':"))
                    limpar_tela()
                    if quer_peso.upper() == "SIM":
                        peso = float(input("indique o peso do exercício (em quilos): "))
                        entrada = {
                            'Tipo de Exercício': tipo_exercicio,
                            'Tipo de Duração': tipo_duracao,
                            'Duração': f'{serie} Série(s) de {duracao} Repetições',
                            'Peso':f'Carga de {peso} quilos'
                        }
                    elif quer_peso.upper() == "NÃO":
                        
                        entrada = {
                            'Tipo de Exercício': tipo_exercicio,
                            'Tipo de Duração': tipo_duracao,
                            'Duração': f'{serie} Série(s) de {duracao} Repetições'
                        }
                    # dados[escolhido][treino_escolhido].pop(exercicio_editado, None)
                    dados[escolhido][treino_escolhido][exercicio_editado] = entrada
                    prosseguir = False

                except ValueError:
                    print("\nEntrada inválida — insira números inteiros. Tente novamente.\n")
                    continue
            else:
                print("Digite um Numero válido")
                print("-------------------------------------------------------")
            
        with open('bd.json', 'w', encoding='utf-8') as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)

        limpar_tela()
        print(f"Exercício '{exercicio_editado}' editado com sucesso")
        print("-------------------------------------------------------")
        input("Pressione ENTER para retornar ao menu de atualizações...")
        limpar_tela()
    
    else:
        limpar_tela()
        print("Exercício não encontrado.")
        print("-------------------------------------------------------")
        input("Insira ENTER para retornar ao menu...")
        limpar_tela()

def adicionar_exercicio(escolhido):
    from limpar_interface import limpar_tela
    print("=======================================================")
    print("LISTA DE TREINOS DO ALUNO")
    print("=======================================================")

    with open('bd.json', 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)

    if escolhido not in dados:
        limpar_tela()
        print("Aluno não encontrado no banco de dados.")
        print("-------------------------------------------------------")
        input("Insira ENTER para retornar ao menu...")
        limpar_tela()
        return

    aluno = dados[escolhido]


    treinos = [nome for nome in aluno.keys() if nome.startswith("Treino")]

    if not treinos:
        limpar_tela()
        print("Este aluno não possui treinos cadastrados.")
        print("-------------------------------------------------------")
        input("Insira ENTER para retornar ao menu...")
        limpar_tela()
        return

    for treino in treinos:
        print(f"- {treino}")
    print("=======================================================")

    treino_escolhido = input("Insira o nome do treino que deseja adicionar um exercício: ").strip()

    if treino_escolhido not in aluno:
        limpar_tela()
        print("Treino não encontrado.")
        print("-------------------------------------------------------")
        input("Insira ENTER para retornar ao menu...")
        limpar_tela()
        return
    if not os.path.exists('bd.json'):
        with open('bd.json', 'w', encoding='utf-8') as arquivo:
            json.dump({}, arquivo, ensure_ascii=False, indent=4)

    with open('bd.json', 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)


    if escolhido not in dados:
        print("Aluno não encontrado no banco de dados.")
        return

    if treino not in dados[escolhido]:
        print("Treino não encontrado para esse aluno.")
        return
    
    limpar_tela()

    print("=======================================================\n"
          "VAMOS ADICIONAR UM EXERCÍCIO!\n"
          "=======================================================\n")
    exercicio = input("Digite o nome do exercício desejado: ").strip()
    limpar_tela()

    while True:
        print("\n TIPOS DE EXERCÍCIO\n"
            "[2] - Força       (Ganho de força muscular, incluindo exercícios anaeróbicos)\n"
            "[1] - Resistência (Ganho de resistência muscular, incluindo exercícios aeróbicos)\n"
            "[0] - Funcional   (Ganho de mobilidade física, incluindo exercícios de equilíbrio)\n")
        print("-------------------------------------------------------")
        tipo_exercicio = str(input("Insira o Nº da opção desejada: ")).strip()
        if tipo_exercicio == "0":
            tipo_exercicio = "Funcional"
            break
        elif tipo_exercicio == "1":
            tipo_exercicio = "Resistência"
            break
        elif tipo_exercicio == "2":
            tipo_exercicio = "Força"
            break
        else:
            print("Digite um Numero válido")
            print("-------------------------------------------------------")

    limpar_tela()
    
    while True:
        print("\nTIPOS DE DURAÇÃO DO EXERCÍCIO\n"
          "[1] - Tempo     (Medido por Minutos/Série)\n"
          "[0] - Repetição (Medido por Repetições/Série)\n")
        print("-------------------------------------------------------")
        
        tipo_duracao = str(input("Insira o Nº da opção desejada: ")).strip()
        limpar_tela()
        if tipo_duracao == "1":
            try:
                serie = int(input("Insira a quantidade de séries deste exercício (em números): ").strip())
                limpar_tela()
                duracao = float(input("Insira o tempo de duração da série (em minutos): ").strip())
                duracao_horas = duracao/60
                tipo_duracao = "Tempo"
                
                limpar_tela()
                quer_velo = str(input("QUER ADICIONAR VELOCIDADE MÉDIA?\nDIGITE 'SIM' OU 'NÃO':"))
                limpar_tela()
                if quer_velo.upper() == "SIM":
                    distância = float(input("indique uma distânica esperada (em quilometros): "))
                    entrada = {
                        'Tipo de Exercício': tipo_exercicio,
                        'Tipo de Duração': tipo_duracao,
                        'Duração': f'{serie} Séries de {duracao} Minutos',
                        'Velocidade Média': f'{distância/duracao_horas} Km/h'
                    }
                elif quer_velo.upper() == "NÃO":
                    entrada = {
                        'Tipo de Exercício': tipo_exercicio,
                        'Tipo de Duração': tipo_duracao,
                        'Duração': f'{serie} Séries de {duracao} Minutos'
                    }

            except ValueError: 
                print("\nEntrada inválida — insira números inteiros. Tente novamente.\n")
                continue

        elif tipo_duracao == "0":
            try:
                serie = int(input("Insira a quantidade de séries deste exercício (em números): ").strip())
                duracao = int(input("Insira a quantidade de repetições da série: ").strip())
                tipo_duracao = "Repetição"
                
                limpar_tela()
                quer_peso = str(input("QUER ADICIONAR UM PESO?\nDIGITE 'SIM' OU 'NÃO':"))
                limpar_tela()
                if quer_peso.upper() == "SIM":
                    peso = float(input("indique o peso do exercício (em quilos): "))
                    entrada = {
                        'Tipo de Exercício': tipo_exercicio,
                        'Tipo de Duração': tipo_duracao,
                        'Duração': f'{serie} Série(s) de {duracao} Repetições',
                        'Peso':f'Carga de {peso} quilos'
                    }
                elif quer_peso.upper() == "NÃO":
                    
                    entrada = {
                        'Tipo de Exercício': tipo_exercicio,
                        'Tipo de Duração': tipo_duracao,
                        'Duração': f'{serie} Série(s) de {duracao} Repetições'
                    }
            except ValueError:
                print("\nEntrada inválida — insira números inteiros. Tente novamente.\n")
                continue
        else:
            print("Digite um Numero válido")
            print("-------------------------------------------------------")

        dados[escolhido][treino][exercicio] = entrada

        with open('bd.json', 'w', encoding='utf-8') as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)
        
        limpar_tela()
        print(f"Exercício '{exercicio}' adicionado ao treino '{treino}' de '{escolhido}'.")
        print ("=======================================================================")
        break
    mais_exercícios = str(input("Quer cadastrar mais exercícios?\n" \
                                "Digite 'SIM' ou 'NÃO': "))
    if mais_exercícios.upper() == "SIM":
        
        limpar_tela()
        return cadastrar_exercicio1(escolhido, treino)
    if mais_exercícios.upper() == "NÃO":
        
        limpar_tela()