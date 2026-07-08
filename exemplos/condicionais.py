# Estruturas condicionais em Python

jogador = str(input("Quem e o melhor jogador do mundo?"))

if jogador == "Messi":
    print("Correto")
elif jogador == "Pelé" :
    print("Correto, mas quero saber atualmente.")
else:
    print("Errado")


"""
Em python não possui o comando switch como C, mas em versoes atuais
existe a função match-case que funciona da mesma forma.

"""

opcao = int(input("Digite uma opçao 1, 2 ou 3:"))

match opcao:
    case 1:
        print("Você escolheu a opção 1.")
    case 2:
        print("Você escolheu a opção 2.")
    case 3:
        print("Você escolheu a opção 3.")
    case _:
        print("Opção inválida.")