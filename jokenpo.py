from random import randint
from time import sleep

def obter_escolha_usuario():
    print('--' * 10)
    print("\033[92mPEDRA\033[92m \033[38;2;255;165;0mPAPEL \033[91mTESOURA\033[91m \033[0m")
    print('--' * 10)
    print('Opções: \n [1] PEDRA \n [2] PAPEL \n [3] TESOURA')

    try:
        opcao = int(input('Qual sua escolha? '))
        if opcao not in [1, 2, 3]:
            print('\033[91mOpção inválida!\033[0m')
            return None
        return opcao
    except ValueError:
        print('\033[91mEntrada inválida. Digite apenas números.\033[0m')
        return None

def mostrar_jokenpo():
    print('\033[38;2;255;0;0m          JO\033[0m')  
    sleep(1)
    print('\033[38;2;0;255;0m          KEN\033[0m')  
    sleep(1)
    print('\033[38;2;0;0;255m          PO\033[0m')  
    sleep(1)

def determinar_resultado(opcao, computador):
    itens = ('Pedra', 'Papel', 'Tesoura')
    print('\033[96m-=\033[0m' * 13)
    print(f'Você escolheu {itens[opcao - 1]}')
    print(f'O computador escolheu {itens[computador]}')
    print('\033[96m-=\033[0m' * 13)

    if computador == 0:  # Computador jogou Pedra
        if opcao == 2:
            print('\033[92mVocê ganhou!\033[0m')
        elif opcao == 1:
            print('\033[96mEmpate!\033[0m')
        elif opcao == 3:
            print('\033[91mVocê perdeu!\033[0m')

    elif computador == 1:  # Computador jogou Papel
        if opcao == 2:
            print('\033[96mEmpate!\033[0m')
        elif opcao == 1:
            print('\033[91mVocê perdeu!\033[0m')
        elif opcao == 3:
            print('\033[92mVocê ganhou!\033[0m')

    elif computador == 2:  # Computador jogou Tesoura
        if opcao == 2:
            print('\033[91mVocê perdeu!\033[0m')
        elif opcao == 1:
            print('\033[92mVocê ganhou!\033[0m')
        elif opcao == 3:
            print('\033[96mEmpate!\033[0m')

def jogar_jokenpo():
    opcao = obter_escolha_usuario()
    if opcao is not None:
        computador = randint(0, 2)
        mostrar_jokenpo()
        determinar_resultado(opcao, computador)

jogar_jokenpo()
