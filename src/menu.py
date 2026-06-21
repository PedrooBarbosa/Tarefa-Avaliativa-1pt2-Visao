import os
import sys
import traceback

while True:
    # Limpa a tela a cada execução para ficar organizado
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print("=== SELECIONE A QUESTÃO QUE DESEJA EXECUTAR ===")
    print("1 - Transformação de Tons de Cinza (Clusterização)")
    print("2 - Subtração de Imagens (Detecção de Corpo)")
    print("3 - Filtro High-Boost vs Passa Alta")
    print("4 - Teorema da Convolução (Ganho Computacional)")
    print("0 - Sair do Programa")
    print("===============================================")
    
    opcao = input("\nDigite o número da opção desejada: ")
    
    if opcao == "0":
        print("\nSaindo... Até logo!")
        break
        
    try:
        if opcao == "1":
            print("\n--- Executando Questão 1 ---")
            import clusterizacao
            # Remove do cache do Python para permitir rodar de novo se o usuário quiser
            sys.modules.pop('clusterizacao', None)
            
        elif opcao == "2":
            print("\n--- Executando Questão 2 ---")
            import subtracao
            sys.modules.pop('subtracao', None)
            
        elif opcao == "3":
            print("\n--- Executando Questão 3 ---")
            import highboost
            sys.modules.pop('highboost', None)
            
        elif opcao == "4":
            print("\n--- Executando Questão 4 ---")
            import convolucao_frequencia
            sys.modules.pop('convolucao_frequencia', None)
            
        else:
            print("\nOpção inválida! Tente novamente.")
            
    except Exception as e:
        print("\n❌ OCORREU UM ERRO AO EXECUTAR A QUESTÃO:")
        print(f"Erro: {e}")
        print("\nDetalhes técnicos do erro:")
        traceback.print_exc()
    
    # Esta linha garante que o menu espere você interagir antes de recomeçar
    input("\nPronto! Pressione ENTER para voltar ao menu...")